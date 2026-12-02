import asyncio
import csv
import json

from conftest import FakeChat, make_ctx
from langchain_core.messages import AIMessage

from scout import cli
from scout.runlog import read_events
from scout.schemas import FirmProfile


class BadJudge(FakeChat):
    """Structured calls fail to parse; the raw message carries what the model sent."""

    def with_structured_output(self, schema, **kw):
        class Runner:
            async def ainvoke(self, messages):
                raw = AIMessage(content="", tool_calls=[{"name": "FirmProfile", "id": "c1",
                                                         "args": {"headcount_min": "None", "sectors": None}}])
                return {"raw": raw, "parsed": None, "parsing_error": ValueError("headcount_min should be an integer")}
        return Runner()


def test_parse_failure_logs_the_raw_model_output(tmp_path):
    ctx = make_ctx(tmp_path, chat=BadJudge())
    out = asyncio.run(ctx.structured("judge", "classify", FirmProfile, [("system", "x"), ("user", "y")]))
    ctx.log.close()
    ev = [e for e in read_events(ctx.log.dir) if e["type"] == "model_call"][0]
    assert out is None and ev["error"].startswith("parse failed")
    assert ev["raw_output"]["tool_calls"][0]["args"] == {"headcount_min": "None", "sectors": None}


def test_successful_call_has_no_raw_output(tmp_path):
    from scout.schemas import DomainChoice
    ctx = make_ctx(tmp_path)
    asyncio.run(ctx.structured("judge", "pick", DomainChoice, [("system", "x"), ("user", "y")]))
    ctx.log.close()
    ev = [e for e in read_events(ctx.log.dir) if e["type"] == "model_call"][0]
    assert "raw_output" not in ev


def _results(input_id, stop_reason):
    return {"input_id": input_id, "status": "partial", "returned": 0, "n": 2, "stop_reason": stop_reason,
            "not_returned": [], "errors": [], "stats": {"seconds": 1, "model_calls": 1, "tokens_total": 10,
                                                        "model_calls_without_token_counts": 0, "tool_calls": 0,
                                                        "tavily_credits_estimated": 0}}


def test_resume_reruns_only_provider_failures_and_keeps_the_old_attempt(tmp_path, monkeypatch):
    inputs = tmp_path / "inputs.yaml"
    inputs.write_text("inputs:\n  - {id: a, criteria: {n: 2}}\n  - {id: b, criteria: {n: 2}}\n"
                      "  - {id: c, criteria: {n: 2}}\n", encoding="utf-8")
    ev = tmp_path / "eval-x"
    for i, reason in (("a", "target_reached"), ("b", "model_error: RateLimitError")):
        (ev / i).mkdir(parents=True)
        (ev / i / "results.json").write_text(json.dumps(_results(i, reason)), encoding="utf-8")
    ran = []

    async def fake_run(criteria, run_dir, input_id=None):
        ran.append(input_id)
        run_dir.mkdir(parents=True)
        res = _results(input_id, "target_reached")
        (run_dir / "results.json").write_text(json.dumps(res), encoding="utf-8")
        return res

    monkeypatch.setattr(cli, "run_scout", fake_run)
    assert cli.main(["eval", str(inputs), "--resume", str(ev)]) == 0
    assert sorted(ran) == ["b", "c"]
    assert json.loads((ev / "b.attempt1" / "results.json").read_text())["stop_reason"].startswith("model_error")
    rows = list(csv.DictReader(open(ev / "summary.csv", encoding="utf-8")))
    assert [r["id"] for r in rows] == ["a", "b", "c"] and all(r["stop_reason"] == "target_reached" for r in rows)
