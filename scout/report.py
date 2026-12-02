"""Render run.jsonl as report.md, a log a person can read top to bottom."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scout.runlog import read_events

MAX_OUTPUT = 1200


def _clip(text: Any, n: int = MAX_OUTPUT) -> str:
    s = text if isinstance(text, str) else json.dumps(text, ensure_ascii=False, default=str)
    return s if len(s) <= n else s[:n] + f"\n... [{len(s) - n} more characters in run.jsonl]"


def render(events: list[dict[str, Any]]) -> str:
    out: list[str] = []
    step = 0
    for e in events:
        t = e["type"]
        at = f"{e['t']:.1f}s"
        if t == "run_start":
            out += [f"# Run {e.get('run_id')}", "", f"- Input id: {e.get('input_id') or '-'}",
                    f"- Criteria: `{json.dumps(e.get('criteria'))}`", f"- Models: `{json.dumps(e.get('models'))}`",
                    f"- Caps: `{json.dumps(e.get('caps'))}`", f"- Code version: {e.get('code_version')}", ""]
        elif t == "plan":
            out += ["## Plan", "", e.get("text") or "(empty)", "", "## Steps", ""]
        elif t == "model_call":
            step += 1
            tok = f"{e.get('input_tokens', '?')} in / {e.get('output_tokens', '?')} out"
            head = f"**{step}. model** ({e.get('role')}, {e.get('purpose')}) at {at}, {e.get('seconds')}s, {tok}"
            out.append(head)
            if e.get("error"):
                out.append(f"  - error: {e['error']}")
            if e.get("reason"):
                out.append(f"  - said: {_clip(e['reason'], 400)}")
            for c in e.get("tool_calls") or []:
                out.append(f"  - asked for `{c['name']}` `{json.dumps(c['args'], ensure_ascii=False)}`")
            if e.get("output") is not None:
                out.append(f"  - returned: `{_clip(e['output'], 600)}`")
            out.append("")
        elif t == "tool_call":
            step += 1
            out += [f"**{step}. tool `{e.get('tool')}`** at {at}, {e.get('seconds')}s"
                    + (f", **error**: {e['error']}" if e.get("error") else ""),
                    f"  - input: `{json.dumps(e.get('input'), ensure_ascii=False)}`", "", "```text",
                    _clip(e.get("output", "")), "```", ""]
        elif t == "verdict":
            out.append(f"  - verdict: **{e.get('status')}** for {e.get('name')} ({e.get('domain')}): {e.get('reason')}")
            for ev in e.get("evidence") or []:
                mark = "found" if ev.get("verified") else "NOT FOUND"
                out.append(f"    - {ev.get('field')}: \"{_clip(ev.get('quote'), 200)}\" ({mark}"
                           + (f" on {ev['source_url']})" if ev.get("source_url") else ")"))
            out.append("")
        elif t == "note":
            out.append(f"  - note at {at}: {json.dumps({k: v for k, v in e.items() if k not in ('seq', 'ts', 't', 'type')})}")
        elif t == "run_end":
            tot = e.get("totals") or {}
            out += ["## Result", "", f"- Status: **{e.get('status')}**, stop reason: {e.get('stop_reason')}"]
            if e.get("crash"):
                out.append(f"- Crash: {e['crash']}")
            for f in (e.get("output") or {}).get("firms", []):
                out.append(f"- {f.get('name')} ({f.get('domain')}): {f.get('firm_type')}, {f.get('hq_city')}, {f.get('hq_state')}")
            if (e.get("output") or {}).get("shortfall"):
                out.append(f"- Shortfall: {e['output']['shortfall']}")
            out += ["", "## Cost", "",
                    f"- Time: {tot.get('seconds')}s",
                    f"- Model calls: {tot.get('model_calls')} (without token counts: {tot.get('model_calls_without_token_counts')})",
                    f"- Tokens: {tot.get('tokens_input')} in, {tot.get('tokens_output')} out, {tot.get('tokens_total')} total",
                    f"- Tool calls: {tot.get('tool_calls')} (searches {tot.get('searches')}, page reads {tot.get('page_reads')}, "
                    f"qualify {tot.get('qualify_calls')})",
                    f"- Tavily credits (estimated): {tot.get('tavily_credits_estimated')}", ""]
    return "\n".join(out) + "\n"


def write_report(run_dir: Path) -> Path:
    path = Path(run_dir) / "report.md"
    path.write_text(render(read_events(run_dir)), encoding="utf-8")
    return path
