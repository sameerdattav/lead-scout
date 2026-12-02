"""Render run.jsonl as report.md: a summary first, then each turn of the agent with the tools it ran.

run.jsonl stays the full record. The report shortens long outputs and folds them into <details> blocks.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from scout.runlog import read_events
from scout.textutil import norm_name, normalize_domain

NESTED = {"verdict", "page_stored", "note", "tavily"}
_PYDANTIC = re.compile(r"^(\w+)\n\s+(.+?) \[type=[^,\]]+(?:, input_value=(.*?), input_type=\w+)?\]", re.M)


# --- small formatting helpers --------------------------------------------------------------------
def _n(x: Any) -> str:
    return f"{x:,}" if isinstance(x, int) else str(x if x is not None else "-")


def _s(x: Any) -> str:
    return f"{x:.1f} s" if isinstance(x, (int, float)) else "-"


def _cell(x: Any) -> str:
    return str(x if x not in (None, "") else "-").replace("|", "\\|").replace("\n", " ")


def _table(head: list[str], rows: list[list[Any]]) -> list[str]:
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(_cell(c) for c in r) + " |" for r in rows]
    return out + [""]


def _details(summary: str, body: str, limit: int = 3000) -> list[str]:
    body = body.strip()
    if len(body) > limit:
        body = body[:limit] + f"\n... ({len(body) - limit:,} more characters in run.jsonl)"
    return ["<details><summary>" + summary + "</summary>", "", "```text", body, "```", "", "</details>", ""]


def short_error(text: str | None) -> str:
    """One line from an error. Validation errors become 'field: message (got value)'."""
    if not text:
        return ""
    fields = [f"{f} {m.split(',')[0].removeprefix('Input ')}" + (f" (got {v})" if v else "")
              for f, m, v in _PYDANTIC.findall(text)]
    if fields:
        return "output did not match the schema: " + "; ".join(fields)
    return text.strip().splitlines()[0][:300]


def _split_progress(output: str) -> tuple[str, str]:
    lines = (output or "").rstrip().splitlines()
    if lines and lines[-1].startswith("[progress]"):
        return "\n".join(lines[:-1]), lines[-1][len("[progress] "):]
    return output or "", ""


def _tokens(e: dict[str, Any]) -> str:
    return f"{_n(e.get('input_tokens'))} in / {_n(e.get('output_tokens'))} out tokens"


# --- linking events ------------------------------------------------------------------------------
def _keys_of_tool(t: dict[str, Any]) -> set[str]:
    inp = t.get("input") or {}
    keys = {normalize_domain(inp.get("domain") or ""), "name:" + norm_name(inp.get("name") or "")}
    body, _ = _split_progress(t.get("output", ""))
    try:
        keys.add(normalize_domain(json.loads(body).get("domain") or ""))
    except (ValueError, AttributeError):
        pass
    return {k for k in keys if k and k != "name:"}


def _keys_of_nested(e: dict[str, Any]) -> set[str]:
    inp = e.get("input") if isinstance(e.get("input"), dict) else {}
    vals = [e.get("domain"), (inp or {}).get("domain"), e.get("url")]
    keys = {normalize_domain(v) for v in vals if v}
    for n in (e.get("name"), (inp or {}).get("name")):
        if n:
            keys.add("name:" + norm_name(n))
    return {k for k in keys if k and k != "name:"}


def _turns(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Each agent turn with its tool calls, and each tool call with the events it caused."""
    turns: list[dict[str, Any]] = []
    for e in events:
        if e["type"] == "model_call" and e.get("purpose") == "act":
            turns.append({"call": e, "tools": [], "loose": []})
        elif not turns:
            continue
        elif e["type"] == "tool_call":
            turns[-1]["tools"].append({"event": e, "inner": []})
        elif e["type"] in NESTED or (e["type"] == "model_call" and e.get("purpose") != "act"):
            turns[-1]["loose"].append(e)
    for turn in turns:
        by_id = {t["event"].get("call"): t for t in turn["tools"] if t["event"].get("call")}
        for e in turn["loose"]:
            target = by_id.get(e.get("call"))
            if target is None:  # logs written before events carried a call id: match by domain or name
                keys = _keys_of_nested(e)
                target = next((t for t in turn["tools"] if t["event"].get("tool") == "qualify_firm"
                               and keys & _keys_of_tool(t["event"])), None)
            (target["inner"] if target else turn.setdefault("unmatched", [])).append(e)
    return turns


# --- one tool call -------------------------------------------------------------------------------
def _tool_lines(i: int, t: dict[str, Any]) -> list[str]:
    e, inner = t["event"], t["inner"]
    tool, inp = e.get("tool"), e.get("input") or {}
    body, _ = _split_progress(e.get("output", ""))
    err = e.get("error")
    took = _s(e.get("seconds"))
    out: list[str] = []

    if tool == "web_search":
        hits = len(re.findall(r"^\[\d+\] ", body, re.M))
        head = f"`web_search` \"{inp.get('query')}\""
        result = f"error: {short_error(err)}" if err else (f"{hits} results" if hits else body.strip()[:120])
        out.append(f"{i}. {head} → {result} · {took}")
        if hits:
            out += [""] + _details("Results", body)
    elif tool == "read_page":
        m = re.search(r"\[showing ([\d,]+) of ([\d,]+) characters; stored as (\S+)\]", body)
        result = f"error: {short_error(err)}" if err else (
            f"{int(m.group(2)):,} characters (model saw {int(m.group(1)):,}), stored as `{m.group(3)}`" if m else body[:120])
        out.append(f"{i}. `read_page` {inp.get('url')} → {result} · {took}")
        if m and not err:
            text = re.sub(r"^<page_text[^>]*>\n|\n</page_text>.*$", "", body, flags=re.S)
            out += [""] + _details("Page text the model saw", text, 2000)
    elif tool == "qualify_firm":
        label = f"{inp.get('name')}" + (f" ({inp.get('domain')})" if inp.get("domain") else "")
        verdict = next((x for x in inner if x["type"] == "verdict"), None)
        if err:
            cause = next((short_error(x.get("error")) for x in inner if x["type"] == "model_call" and x.get("error")), "")
            result = f"**error**: {cause or short_error(err)}"
        elif verdict:
            result = f"**{verdict.get('status')}**" + ("" if verdict.get("reason") == "ok" else f": {verdict.get('reason')}")
        else:
            try:
                d = json.loads(body)
                result = f"{d.get('status')}" + (f": {d.get('reason') or d.get('previous')}" if d.get("reason") or d.get("previous") else "")
            except ValueError:
                result = body.strip()[:160]
        out.append(f"{i}. `qualify_firm` {label} → {result} · {took}")
        for x in inner:
            if x["type"] == "model_call":
                what = "classifier" if x.get("purpose") == "classify_firm" else x.get("purpose")
                out.append(f"   - {what}: {_tokens(x)}, {_s(x.get('seconds'))}"
                           + (" (failed)" if x.get("error") else ""))
        pages = [x for x in inner if x["type"] == "page_stored"]
        if pages:
            out.append(f"   - pages read from the firm's site: {len(pages)}")
        for x in inner:
            if x["type"] == "note" and x.get("step") == "given_domain_empty":
                found = x.get("found_domain")
                out.append(f"   - {x.get('given_domain')} gave no site; looked up by name: "
                           + (found if found and found != x.get("given_domain") else "nothing better found"))
            elif x["type"] == "note":
                out.append(f"   - note: {x.get('step')}: {short_error(x.get('error'))}")
        if verdict and verdict.get("evidence"):
            def counts(ev: dict) -> str:
                if ev.get("verified"):
                    return "yes"
                return f"**no: {ev['guard']}**" if ev.get("guard") else "**no: not on the pages**"
            rows = [[ev.get("field"), counts(ev), (ev.get("quote") or "")[:160], ev.get("source_url")]
                    for ev in verdict["evidence"]]
            facts = ", ".join(f"{k}: {verdict.get(k)}" for k in ("firm_type", "hq_city", "hq_state", "headcount")
                              if verdict.get(k))
            out += ["", f"Classified as {facts}.", ""] + _table(["Field", "Counts as proof", "Quote", "Page"], rows)
    elif tool == "finish":
        out.append(f"{i}. `finish` → \"{inp.get('reason')}\"")
    else:
        out.append(f"{i}. `{tool}` {json.dumps(inp, ensure_ascii=False)} → "
                   + (f"error: {short_error(err)}" if err else body.strip()[:160]))
    raw = [x for x in inner if x["type"] == "tavily"]
    if raw:
        out.append(f"   - raw Tavily responses: " + ", ".join(f"`{x.get('path')}`" + (" (failed)" if x.get("error") else "")
                                                         for x in raw))
    if body.startswith("Not run:"):
        out[-1] = f"{i}. `{tool}` → {body.strip()}"
    return out + [""]


# --- the whole report ----------------------------------------------------------------------------
def render(events: list[dict[str, Any]]) -> str:
    start = next((e for e in events if e["type"] == "run_start"), {})
    end = next((e for e in reversed(events) if e["type"] == "run_end"), None)
    plan = next((e for e in events if e["type"] == "plan"), None)
    verdicts = [e for e in events if e["type"] == "verdict"]
    tot = (end or {}).get("totals") or {}
    c = start.get("criteria") or {}
    models = start.get("models") or {}
    returned = [v for v in verdicts if v.get("status") == "qualified"][: c.get("n") or 0]

    out = [f"# Run {start.get('run_id', '?')}", ""]
    if end:
        out.append(f"> **{(end.get('status') or '?').capitalize()}**: {len((end.get('output') or {}).get('firms') or [])} "
                   f"of {c.get('n')} firms found. Stopped because: {end.get('stop_reason')}. "
                   f"{_s(tot.get('seconds'))}, {_n(tot.get('model_calls'))} model calls, "
                   f"{_n(tot.get('tokens_total'))} tokens, {_n(tot.get('tool_calls'))} tool calls, "
                   f"about {_n(tot.get('tavily_credits_estimated'))} Tavily credits.")
    else:
        out.append("> The run did not finish: there is no run_end event.")
    out += ["", "| Criteria | |", "|---|---|",
            f"| States | {', '.join(c.get('states') or []) or 'any'} |",
            f"| Firm types | {', '.join(c.get('firm_types') or [])} |",
            f"| Max headcount | {c.get('max_headcount')} |",
            f"| Sector hints | {', '.join(c.get('sectors') or []) or 'none'} |",
            f"| Firms wanted (N) | {c.get('n')} |",
            f"| Models | agent: `{models.get('scout')}`, classifier: `{models.get('judge')}` |",
            f"| Input id, code version | {start.get('input_id') or '-'}, {start.get('code_version')} |", ""]

    # Result
    out += ["## Result", ""]
    if end and end.get("crash"):
        out += [f"**Crashed:** {end['crash']}", ""]
    if (end or {}).get("output", {}).get("shortfall"):
        out += [f"Shortfall: {end['output']['shortfall']}", ""]
    if returned:
        rows = [[i, v.get("name"), v.get("website"), v.get("firm_type"),
                 ", ".join(x for x in (v.get("hq_city"), v.get("hq_state")) if x), v.get("headcount"),
                 f"{sum(1 for ev in v.get('evidence') or [] if ev.get('verified'))} of {len(v.get('evidence') or [])}"]
                for i, v in enumerate(returned, 1)]
        out += ["**Firms returned**", ""] + _table(["#", "Firm", "Website", "Type", "HQ", "Headcount", "Quotes on page"], rows)
    others = [v for v in verdicts if v not in returned]
    if others:
        out += ["**Checked, not returned**", ""] + _table(
            ["Firm", "Domain", "Result", "Reason"],
            [[v.get("name"), v.get("domain"), v.get("status"), v.get("reason")] for v in others])
    turns = _turns(events)
    failed = [t for turn in turns for t in turn["tools"] if t["event"].get("error")]
    if failed:
        rows = []
        for t in failed:
            f, inp = t["event"], t["event"].get("input") or {}
            cause = next((short_error(x.get("error")) for x in t["inner"] if x["type"] == "model_call" and x.get("error")), "")
            rows.append([f.get("tool"), inp.get("name") or inp.get("query") or inp.get("url"),
                         inp.get("domain"), cause or short_error(f.get("error"))])
        out += ["**Tool calls that failed**", ""] + _table(["Tool", "Input", "Domain", "Error"], rows)

    # Plan
    out += ["## Plan", "", (plan or {}).get("text") or "(no plan was written)", ""]
    plan_call = next((e for e in events if e["type"] == "model_call" and e.get("purpose") == "plan"), None)
    if plan_call:
        out += [f"_Planning call: {_tokens(plan_call)}, {_s(plan_call.get('seconds'))}._", ""]

    # Steps
    out += ["## Steps", ""]
    for k, turn in enumerate(turns, 1):
        call = turn["call"]
        out += [f"### Turn {k} · at {_s(call.get('t'))} · {_tokens(call)} · {_s(call.get('seconds'))}", ""]
        if call.get("error"):
            out += [f"Model call failed: {short_error(call['error'])}", ""]
        if call.get("reason"):
            out += ["> " + call["reason"].replace("\n", "\n> "), ""]
        if not call.get("tool_calls") and not call.get("error"):
            out += ["No tool was called, so the run ended here.", ""]
        progress = ""
        for i, t in enumerate(turn["tools"], 1):
            out += _tool_lines(i, t)
            progress = _split_progress(t["event"].get("output", ""))[1] or progress
        for x in turn.get("unmatched", []):
            out += [f"- {x['type']}: {short_error(x.get('error')) or x.get('reason') or ''}"]
        if progress:
            out += [f"_After this turn: {progress}._", ""]

    # Cost
    calls = [e for e in events if e["type"] == "model_call"]
    if calls:
        rows = []
        for purpose in dict.fromkeys(e.get("purpose") for e in calls):
            group = [e for e in calls if e.get("purpose") == purpose]
            ins = [e["input_tokens"] for e in group if isinstance(e.get("input_tokens"), int)]
            outs = [e["output_tokens"] for e in group if isinstance(e.get("output_tokens"), int)]
            rows.append([purpose, len(group), sum(1 for e in group if e.get("error")), _n(sum(ins)), _n(sum(outs)),
                         _s(sum(e.get("seconds") or 0 for e in group))])
        out += ["## Cost by step", ""] + _table(["Model step", "Calls", "Failed", "Input tokens", "Output tokens", "Time"], rows)
    tools = [e for e in events if e["type"] == "tool_call"]
    if tools:
        rows = [[name, sum(1 for e in tools if e.get("tool") == name),
                 sum(1 for e in tools if e.get("tool") == name and e.get("error")),
                 _s(sum(e.get("seconds") or 0 for e in tools if e.get("tool") == name))]
                for name in dict.fromkeys(e.get("tool") for e in tools)]
        out += _table(["Tool", "Calls", "Failed", "Time"], rows)
    if tot:
        out += [f"Totals: {_s(tot.get('seconds'))}; {_n(tot.get('tokens_input'))} input and "
                f"{_n(tot.get('tokens_output'))} output tokens; {_n(tot.get('model_calls_without_token_counts'))} "
                f"model calls without token counts; about {_n(tot.get('tavily_credits_estimated'))} Tavily credits.", ""]
    return "\n".join(out)


def write_report(run_dir: Path) -> Path:
    path = Path(run_dir) / "report.md"
    path.write_text(render(read_events(run_dir)), encoding="utf-8")
    return path
