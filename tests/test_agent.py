import asyncio
import json

from conftest import FakeChat, FakeTavily, ai, make_cfg

from scout.agent import run_scout
from scout.runlog import read_events
from scout.schemas import Criteria


def go(tmp_path, script, criteria=None, tavily=None, usage="default", **caps):
    chat = FakeChat(script) if usage == "default" else FakeChat(script, usage=usage)
    run_dir = tmp_path / "run"
    res = asyncio.run(run_scout(criteria or Criteria(n=2), run_dir, chat_factory=lambda role: chat,
                                tavily=tavily or FakeTavily(), cfg=make_cfg(**caps)))
    return res, read_events(run_dir), run_dir


PLAN = ai("1. Search lists of boutique banks. 2. Qualify the firms named. 3. Stop at 2.")


def test_reaches_target_and_writes_a_complete_log(tmp_path):
    script = [PLAN,
              ai("Look for lists first.", [("web_search", {"query": "top boutique investment banks Chicago"})]),
              ai("Read the list.", [("read_page", {"url": "https://lists.example.org/top-boutiques"})]),
              ai("Check both firms.", [("qualify_firm", {"name": "Acme Advisors", "domain": "acmeadvisors.com"}),
                                       ("qualify_firm", {"name": "Beta Partners", "domain": "betapartners.com"})])]
    res, events, run_dir = go(tmp_path, script)
    assert res["status"] == "complete" and res["stop_reason"] == "target_reached"
    assert [f["domain"] for f in res["firms"]] == ["acmeadvisors.com", "betapartners.com"]
    types = [e["type"] for e in events]
    assert types[0] == "run_start" and types[-1] == "run_end" and "plan" in types
    assert events[0]["criteria"]["n"] == 2 and events[0]["system_prompt"]
    tool_events = [e for e in events if e["type"] == "tool_call"]
    assert len(tool_events) == 4 and all(e["output"] and "input" in e for e in tool_events)
    acts = [e for e in events if e["type"] == "model_call" and e["purpose"] == "act"]
    assert acts[0]["reason"] == "Look for lists first." and acts[0]["tool_calls"][0]["name"] == "web_search"
    assert events[-1]["totals"]["tokens_total"] > 0 and events[-1]["totals"]["tavily_credits_estimated"] > 0
    report = (run_dir / "report.md").read_text(encoding="utf-8")
    assert "> **Complete**: 2 of 2 firms found." in report and "### Turn 3" in report
    assert report.count("→ **qualified**") == 2 and "**Firms returned**" in report
    assert all(e.get("call") for e in events if e["type"] in ("verdict", "page_stored", "tavily"))
    raw = [e for e in events if e["type"] == "tavily"]
    assert raw and all((run_dir / e["path"]).exists() for e in raw)
    assert "raw Tavily responses" in report
    assert json.loads((run_dir / "results.json").read_text(encoding="utf-8"))["returned"] == 2


def test_report_shows_name_lookup_and_blocked_quotes(tmp_path):
    from conftest import judge
    from scout.schemas import Evidence, FirmProfile

    def handler(schema, messages):
        out = judge(schema, messages)
        if isinstance(out, FirmProfile) and out.firm_name == "Acme Advisors":
            out.evidence.append(Evidence(field="headcount", quote="independent M&A advisory firm serving"))
        return out

    script = [PLAN, ai("Check Acme.", [("qualify_firm", {"name": "Acme Advisors", "domain": "acme-advisors.com"})])]
    chat = FakeChat(script, handler=handler)
    run_dir = tmp_path / "run"
    asyncio.run(run_scout(Criteria(n=1), run_dir, chat_factory=lambda role: chat, tavily=FakeTavily(), cfg=make_cfg()))
    report = (run_dir / "report.md").read_text(encoding="utf-8")
    assert "acme-advisors.com gave no site; looked up by name: acmeadvisors.com" in report
    assert "no: gives no number" in report


def test_model_that_calls_no_tool_ends_cleanly(tmp_path):
    res, events, _ = go(tmp_path, [PLAN, ai("I think we are done.")])
    assert res["status"] == "partial" and res["stop_reason"] == "model_stopped" and "shortfall" in res
    assert events[-1]["type"] == "run_end"


def test_finish_tool_stops_the_run(tmp_path):
    res, _, _ = go(tmp_path, [PLAN, ai("Nothing more to find.", [("finish", {"reason": "no more sources"})])])
    assert res["stop_reason"] == "model_finished" and res["finish_reason"] == "no more sources"


def test_tool_call_cap_stops_the_run(tmp_path):
    script = [PLAN] + [ai("search", [("web_search", {"query": f"q{i}"})]) for i in range(10)]
    res, _, _ = go(tmp_path, script, max_tool_calls=3)
    assert res["stop_reason"] == "max_tool_calls" and res["stats"]["tool_calls"] == 3


def test_consecutive_tool_errors_stop_the_run(tmp_path):
    script = [PLAN] + [ai("try", [("web_search", {"query": f"q{i}"})]) for i in range(10)]
    res, events, _ = go(tmp_path, script, tavily=FakeTavily(fail=True))
    assert res["stop_reason"] == "max_consecutive_errors" and res["status"] == "partial"
    assert sum(1 for e in events if e["type"] == "tool_call" and e["error"]) == 3


def test_model_error_still_writes_results(tmp_path):
    res, events, run_dir = go(tmp_path, [PLAN, RuntimeError("429 rate limited")])
    assert res["stop_reason"] == "model_error: RuntimeError"
    assert any(e["type"] == "model_call" and e.get("error") for e in events)
    assert (run_dir / "results.json").exists() and events[-1]["type"] == "run_end"


def test_missing_usage_is_logged_as_unknown(tmp_path):
    res, events, _ = go(tmp_path, [ai("plan", usage=None), ai("done", usage=None)], usage=None)
    calls = [e for e in events if e["type"] == "model_call"]
    assert calls and all(e["input_tokens"] == "unknown" for e in calls)
    assert res["stats"]["model_calls_without_token_counts"] == len(calls)


def test_plan_tool_calls_are_not_run(tmp_path):
    tav = FakeTavily()
    res, events, _ = go(tmp_path, [ai("plan", [("web_search", {"query": "sneaky"})]), ai("done")], tavily=tav)
    assert tav.searches == [] and not [e for e in events if e["type"] == "tool_call"]
