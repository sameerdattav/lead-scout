import asyncio

import pytest
from conftest import FakeTavily, make_ctx, make_cfg

from scout.runlog import read_events
from scout.tools import check_url, run_tool

CFG = make_cfg()


@pytest.mark.parametrize("url", ["http://localhost:8000/x", "file:///C:/secrets.txt", "http://127.0.0.1/",
                                 "http://10.0.0.5/admin", "http://[::1]/", "http://intranet/", "ftp://x.com/a",
                                 "https://router.local/", "https://en.wikipedia.org/wiki/Bank"])
def test_url_guard_refuses(url):
    assert check_url(url, CFG) is not None


def test_url_guard_allows_public_pages():
    assert check_url("https://www.prnewswire.com/news/acme-advises-x.html", CFG) is None


def call(ctx, name, args):
    return asyncio.run(run_tool(ctx, name, args))


def test_search_returns_redacted_snippets_and_progress(tmp_path):
    ctx = make_ctx(tmp_path)
    text, err = call(ctx, "web_search", {"query": "boutique banks Chicago"})
    assert not err and "lists.example.org/top-boutiques" in text and "[email]" in text
    assert text.splitlines()[-1].startswith("[progress] qualified 0/2")


def test_read_page_wraps_and_stores_text(tmp_path):
    ctx = make_ctx(tmp_path)
    text, err = call(ctx, "read_page", {"url": "https://lists.example.org/top-boutiques"})
    assert not err and text.startswith('<page_text url="https://lists.example.org/top-boutiques">')
    assert "stored as pages/" in text


def test_refused_url_is_an_error_and_never_fetched(tmp_path):
    tav = FakeTavily()
    ctx = make_ctx(tmp_path, tavily=tav)
    text, err = call(ctx, "read_page", {"url": "http://localhost/admin"})
    assert err and "refused" in text and tav.extracts == []


def test_errors_go_back_to_the_model_and_the_log(tmp_path):
    ctx = make_ctx(tmp_path, tavily=FakeTavily(fail=True))
    text, err = call(ctx, "qualify_firm", {"name": "Acme", "domain": "acmeadvisors.com"})
    assert err and text.startswith("ERROR: ConnectionError")
    assert ctx.errors and ctx.errors[0]["status"] == "error" and not ctx.not_returned
    ctx.log.close()
    ev = [e for e in read_events(ctx.log.dir) if e["type"] == "tool_call"][0]
    assert ev["error"].startswith("ConnectionError") and ev["input"] == {"name": "Acme", "domain": "acmeadvisors.com"}


def test_unknown_tool_and_bad_arguments(tmp_path):
    ctx = make_ctx(tmp_path)
    assert call(ctx, "delete_everything", {})[1]
    text, err = call(ctx, "web_search", {})
    assert err and "bad arguments" in text


def test_budget_blocks_a_tool_without_running_it(tmp_path):
    tav = FakeTavily()
    ctx = make_ctx(tmp_path, tavily=tav, max_searches=1)
    call(ctx, "web_search", {"query": "a"})
    text, err = call(ctx, "web_search", {"query": "b"})
    assert not err and "max_searches budget is used up" in text and tav.searches == ["a"]


def test_raw_tavily_responses_are_recorded_and_redacted(tmp_path):
    import json
    ctx = make_ctx(tmp_path)
    call(ctx, "web_search", {"query": "boutique banks Chicago"})
    ctx.log.close()
    ev = [e for e in read_events(ctx.log.dir) if e["type"] == "tavily"]
    assert len(ev) == 1 and ev[0]["method"] == "search" and ev[0]["results"] == 1 and "call" not in ev[0]
    assert ev[0]["request"]["exclude_domains"].endswith("domains")
    rec = json.loads((ctx.log.dir / ev[0]["path"]).read_text(encoding="utf-8"))
    assert rec["args"] == ["boutique banks Chicago"] and isinstance(rec["kwargs"]["exclude_domains"], list)
    assert "[email]" in rec["response"]["results"][0]["content"]


def test_failed_tavily_call_is_recorded(tmp_path):
    import json
    ctx = make_ctx(tmp_path, tavily=FakeTavily(fail=True))
    call(ctx, "web_search", {"query": "x"})
    ctx.log.close()
    ev = [e for e in read_events(ctx.log.dir) if e["type"] == "tavily"][0]
    assert ev["error"].startswith("ConnectionError") and ev["credits"] == 0
    assert json.loads((ctx.log.dir / ev["path"]).read_text(encoding="utf-8"))["response"] is None
