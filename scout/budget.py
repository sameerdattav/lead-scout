"""Per-run caps and counters. Code enforces them; the model only sees the remaining numbers."""
from __future__ import annotations

import time
from typing import Any

TOOL_CAP = {"web_search": ("searches", "max_searches"), "read_page": ("page_reads", "max_page_reads"),
            "qualify_firm": ("qualify", "max_qualify")}


class Budget:
    def __init__(self, caps: dict[str, Any]):
        self.caps = dict(caps)
        self._t0 = time.monotonic()
        self.model_calls = 0
        self.tool_calls = 0
        self.searches = 0
        self.page_reads = 0
        self.qualify = 0
        self.tokens_in = 0
        self.tokens_out = 0
        self.unknown_token_calls = 0
        self.tokens_by_role: dict[str, dict[str, int]] = {}
        self.tavily_credits = 0
        self.consecutive_errors = 0

    def seconds(self) -> float:
        return time.monotonic() - self._t0

    def add_model_call(self, role: str, usage: dict[str, Any] | None) -> tuple[Any, Any]:
        """Count a model call. Returns (input_tokens, output_tokens), or 'unknown' when the provider sent none."""
        self.model_calls += 1
        if not usage or usage.get("input_tokens") is None:
            self.unknown_token_calls += 1
            return "unknown", "unknown"
        i, o = int(usage.get("input_tokens") or 0), int(usage.get("output_tokens") or 0)
        self.tokens_in += i
        self.tokens_out += o
        r = self.tokens_by_role.setdefault(role, {"input": 0, "output": 0, "calls": 0})
        r["input"] += i
        r["output"] += o
        r["calls"] += 1
        return i, o

    def model_call_allowed(self) -> str | None:
        if self.model_calls >= self.caps["max_model_calls"]:
            return "max_model_calls"
        if self.tokens_in + self.tokens_out >= self.caps["max_tokens"]:
            return "max_tokens"
        return None

    def allow_tool(self, name: str) -> str | None:
        """None if the tool may run now; otherwise the cap that blocks it."""
        if self.tool_calls >= self.caps["max_tool_calls"]:
            return "max_tool_calls"
        if name in TOOL_CAP:
            counter, cap = TOOL_CAP[name]
            if getattr(self, counter) >= self.caps[cap]:
                return cap
        return None

    def count_tool(self, name: str) -> None:
        self.tool_calls += 1
        if name in TOOL_CAP:
            counter, _ = TOOL_CAP[name]
            setattr(self, counter, getattr(self, counter) + 1)

    def exceeded(self) -> str | None:
        """A cap that ends the run, or None."""
        if self.consecutive_errors >= self.caps["max_consecutive_errors"]:
            return "max_consecutive_errors"
        if self.seconds() >= self.caps["max_seconds"]:
            return "max_seconds"
        if self.tool_calls >= self.caps["max_tool_calls"]:
            return "max_tool_calls"
        return self.model_call_allowed()

    def remaining(self, name: str) -> int:
        counter, cap = TOOL_CAP[name]
        return max(0, self.caps[cap] - getattr(self, counter))

    def summary(self) -> dict[str, Any]:
        return {"seconds": round(self.seconds(), 1), "model_calls": self.model_calls,
                "tokens_input": self.tokens_in, "tokens_output": self.tokens_out,
                "tokens_total": self.tokens_in + self.tokens_out,
                "model_calls_without_token_counts": self.unknown_token_calls,
                "tokens_by_role": self.tokens_by_role, "tool_calls": self.tool_calls, "searches": self.searches,
                "page_reads": self.page_reads, "qualify_calls": self.qualify,
                "tavily_credits_estimated": self.tavily_credits}
