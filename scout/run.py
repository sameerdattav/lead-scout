"""Everything one run shares: criteria, log, budget, claimed domains, results, and the logged model and Tavily calls."""
from __future__ import annotations

import asyncio
import time
from pathlib import Path
from typing import Any, Callable

from scout import settings
from scout.budget import Budget
from scout.runlog import RunLog
from scout.schemas import Criteria


class BudgetExhausted(Exception):
    pass


class RunContext:
    def __init__(self, criteria: Criteria, run_dir: Path, *, cfg: dict[str, Any] | None = None,
                 chat_factory: Callable[[str], Any] | None = None, tavily: Any = None):
        self.criteria = criteria
        self.cfg = cfg or settings.cfg()
        self.run_id = Path(run_dir).name
        self.log = RunLog(run_dir)
        self.budget = Budget(self.cfg["budget"])
        self._chat_factory = chat_factory or settings.chat_model
        self._chats: dict[str, Any] = {}
        self._tavily = tavily
        self._tavily_n = 0
        conc = self.cfg["concurrency"]
        self.llm_slots = asyncio.Semaphore(conc["llm"])
        self.tavily_slots = asyncio.Semaphore(conc["tavily"])
        # key (domain, or "name:<slug>" before a domain is known) -> status. Claimed before any await.
        self.claims: dict[str, str] = {}
        self.qualified: list[dict[str, Any]] = []
        self.surplus: list[dict[str, Any]] = []
        self.not_returned: list[dict[str, Any]] = []
        self.errors: list[dict[str, Any]] = []
        self.finish_reason: str | None = None

    # --- clients -------------------------------------------------------------------------------
    def chat(self, role: str):
        if role not in self._chats:
            self._chats[role] = self._chat_factory(role)
        return self._chats[role]

    def model_label(self, role: str) -> str:
        try:
            return settings.model_name(role)
        except RuntimeError:
            return "unset"

    def tavily(self):
        if self._tavily is None:
            self._tavily = settings.tavily_client()
        return self._tavily

    async def tavily_call(self, method: str, *args: Any, credits: int = 1, **kwargs: Any) -> dict[str, Any]:
        """Call Tavily, then record the full request and raw response in tavily/NNNN-<method>.json (redacted)
        and log one `tavily` event pointing to it. The recordings make later replays possible."""
        self._tavily_n += 1
        rel = f"tavily/{self._tavily_n:04d}-{method}.json"
        t0 = time.monotonic()
        res: Any = None
        error: str | None = None
        try:
            async with self.tavily_slots:
                res = await getattr(self.tavily(), method)(*args, **kwargs)
            self.budget.tavily_credits += credits
            return res
        except Exception as e:
            error = f"{type(e).__name__}: {e}"[:500]
            raise
        finally:
            seconds = round(time.monotonic() - t0, 2)
            self.log.save_json(rel, {"method": method, "args": list(args), "kwargs": kwargs, "seconds": seconds,
                                     "error": error, "response": res})
            shown = {k: (f"{len(v)} domains" if k == "exclude_domains" else v) for k, v in kwargs.items()}
            results = res.get("results") if isinstance(res, dict) else None
            self.log.event("tavily", method=method, request={"args": list(args), **shown}, seconds=seconds,
                           results=len(results) if isinstance(results, list) else None,
                           credits=credits if error is None else 0, error=error, path=rel)

    # --- model calls, each logged as one model_call event ---------------------------------------
    def _check_model_budget(self) -> None:
        if cap := self.budget.model_call_allowed():
            raise BudgetExhausted(cap)

    async def model_call(self, role: str, purpose: str, messages: list, tools: list | None = None, **extra: Any):
        """Free-form call (the agent's turns). Returns the AIMessage."""
        self._check_model_budget()
        chat = self.chat(role)
        if tools:
            chat = chat.bind_tools(tools)
        t0 = time.monotonic()
        try:
            async with self.llm_slots:
                msg = await chat.ainvoke(messages)
        except Exception as e:
            self.budget.add_model_call(role, None)
            self.log.event("model_call", role=role, model=self.model_label(role), purpose=purpose, **extra,
                           seconds=round(time.monotonic() - t0, 2), error=f"{type(e).__name__}: {e}"[:500])
            raise
        i, o = self.budget.add_model_call(role, getattr(msg, "usage_metadata", None))
        self.log.event("model_call", role=role, model=self.model_label(role), purpose=purpose,
                       seconds=round(time.monotonic() - t0, 2), input_tokens=i, output_tokens=o,
                       reason=_text(msg)[:1000], **extra,
                       tool_calls=[{"name": c["name"], "args": c["args"], "id": c.get("id")}
                                   for c in (getattr(msg, "tool_calls", None) or [])])
        return msg

    async def structured(self, role: str, purpose: str, schema: type, messages: list, input_summary: Any = None):
        """Call that must return `schema`. Returns the parsed object, or None if the model's output did not parse."""
        self._check_model_budget()
        runner = self.chat(role).with_structured_output(schema, method="function_calling", include_raw=True)
        t0 = time.monotonic()
        try:
            async with self.llm_slots:
                out = await runner.ainvoke(messages)
        except Exception as e:
            self.budget.add_model_call(role, None)
            self.log.event("model_call", role=role, model=self.model_label(role), purpose=purpose, input=input_summary,
                           seconds=round(time.monotonic() - t0, 2), error=f"{type(e).__name__}: {e}"[:500])
            raise
        raw, parsed, err = out.get("raw"), out.get("parsed"), out.get("parsing_error")
        i, o = self.budget.add_model_call(role, getattr(raw, "usage_metadata", None))
        self.log.event("model_call", role=role, model=self.model_label(role), purpose=purpose, input=input_summary,
                       seconds=round(time.monotonic() - t0, 2), input_tokens=i, output_tokens=o,
                       output=parsed.model_dump() if parsed is not None else None,
                       error=(f"parse failed: {err}"[:500] if parsed is None else None),
                       **({"raw_output": _raw_output(raw)} if parsed is None else {}))
        return parsed


def _raw_output(msg: Any) -> dict[str, Any]:
    """What the model actually sent, kept when its answer did not parse."""
    if msg is None:
        return {"missing": True}
    extra = getattr(msg, "additional_kwargs", None) or {}
    return {"content": _text(msg)[:4000],
            "tool_calls": [{"name": c.get("name"), "args": c.get("args")} for c in (getattr(msg, "tool_calls", None) or [])],
            "invalid_tool_calls": [{"name": c.get("name"), "args": str(c.get("args"))[:8000], "error": c.get("error")}
                                   for c in (getattr(msg, "invalid_tool_calls", None) or [])],
            "provider_tool_calls": [str(((c or {}).get("function") or {}).get("arguments"))[:8000]
                                    for c in (extra.get("tool_calls") or [])]}


def _text(msg: Any) -> str:
    content = getattr(msg, "content", "")
    if isinstance(content, list):
        return " ".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in content).strip()
    return str(content or "").strip()
