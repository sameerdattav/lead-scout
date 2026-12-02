import asyncio
import json

from scout.budget import Budget
from scout.redact import redact
from scout.runlog import RunLog, read_events

CAPS = {"max_model_calls": 3, "max_tool_calls": 4, "max_searches": 2, "max_page_reads": 2, "max_qualify": 2,
        "max_tokens": 1000, "max_seconds": 600, "max_consecutive_errors": 3}


def test_redaction_keeps_addresses_and_dates():
    text = ("Call (212) 555-1234 or +1 312.555.9876, email jane.doe@acme.com. "
            "Office: 100 Wacker Dr, Chicago, IL 60601-1234. Founded 2026-10-15, since 1998.")
    out = redact(text)
    assert "555" not in out and "jane.doe" not in out
    assert out.count("[phone]") == 2 and "[email]" in out
    assert "IL 60601-1234" in out and "2026-10-15" in out and "1998" in out


def test_log_events_are_redacted_ordered_json(tmp_path):
    log = RunLog(tmp_path)

    async def write(i):
        await asyncio.sleep(0)
        log.event("tool_call", i=i, output=f"contact jane{i}@acme.com")

    async def main():
        await asyncio.gather(*(write(i) for i in range(50)))

    asyncio.run(main())
    log.close()
    lines = (tmp_path / "run.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 50
    events = [json.loads(x) for x in lines]
    assert [e["seq"] for e in events] == list(range(1, 51))
    assert all(e["output"] == "contact [email]" for e in events)
    assert read_events(tmp_path)[0]["type"] == "tool_call"


def test_saved_pages_are_redacted(tmp_path):
    log = RunLog(tmp_path)
    rel = log.save_page("https://acme.com/contact", "Write to info@acme.com")
    log.close()
    assert (tmp_path / rel).read_text(encoding="utf-8").endswith("Write to [email]")


def test_budget_caps():
    b = Budget(CAPS)
    assert b.allow_tool("web_search") is None
    b.count_tool("web_search")
    b.count_tool("web_search")
    assert b.allow_tool("web_search") == "max_searches"
    assert b.allow_tool("read_page") is None
    b.count_tool("finish")
    b.count_tool("finish")
    assert b.allow_tool("read_page") == "max_tool_calls" and b.exceeded() == "max_tool_calls"


def test_budget_tokens_unknown_is_not_zero():
    b = Budget(CAPS)
    assert b.add_model_call("scout", None) == ("unknown", "unknown")
    assert b.add_model_call("scout", {"input_tokens": 600, "output_tokens": 500}) == (600, 500)
    assert b.summary()["model_calls_without_token_counts"] == 1
    assert b.exceeded() == "max_tokens"


def test_short_error_for_validation_failures():
    from scout.report import short_error
    err = ("parse failed: 2 validation errors for FirmProfile\nheadcount_min\n  Input should be a valid integer, unable to parse "
           "string as an integer [type=int_parsing, input_value='None', input_type=str]\n    For further information visit x\n"
           "sectors\n  Input should be a valid list [type=list_type, input_value=None, input_type=NoneType]")
    assert short_error(err) == ("output did not match the schema: headcount_min should be a valid integer (got 'None'); "
                                "sectors should be a valid list (got None)")
    assert short_error("ConnectionError: down\nmore") == "ConnectionError: down"
