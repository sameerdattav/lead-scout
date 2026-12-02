import asyncio

from conftest import FakeChat, FakeTavily, make_ctx

from scout.qualify import qualify_firm
from scout.runlog import read_events
from scout.schemas import Criteria, FirmProfile


def run(coro):
    return asyncio.run(coro)


def test_resolves_name_and_qualifies_with_sourced_evidence(tmp_path):
    ctx = make_ctx(tmp_path)
    out = run(qualify_firm(ctx, "Acme Advisors"))
    assert out["status"] == "qualified" and out["domain"] == "acmeadvisors.com" and out["hq_state"] == "IL"
    rec = ctx.qualified[0]
    assert all(e["verified"] and e["source_url"] == "https://acmeadvisors.com/about" for e in rec["evidence"])
    ctx.log.close()
    stored = [e for e in read_events(ctx.log.dir) if e["type"] == "page_stored"]
    assert len(stored) == 1
    page = (ctx.log.dir / stored[0]["path"]).read_text(encoding="utf-8")
    assert "555-0100" not in page and "[phone]" in page   # redacted before storage and before the model sees it


def test_rejects_private_equity_fund(tmp_path):
    ctx = make_ctx(tmp_path)
    out = run(qualify_firm(ctx, "Zeta", "zetacap.com"))
    assert out["status"] == "rejected" and out["reason"] == "type:private_equity_or_vc"
    assert ctx.not_returned and not ctx.qualified


def test_denylist_short_circuits_without_fetching(tmp_path):
    tav = FakeTavily()
    ctx = make_ctx(tmp_path, tavily=tav)
    out = run(qualify_firm(ctx, "Evercore"))
    assert out["status"] == "rejected" and "denylist" in out["reason"]
    assert tav.site_fetches == 0 and not tav.searches


def test_directory_domain_is_refused(tmp_path):
    out = run(qualify_firm(make_ctx(tmp_path), "Acme", "pitchbook.com"))
    assert out["status"] == "refused"


def test_same_domain_twice_in_parallel_is_checked_once(tmp_path):
    chat, tav = FakeChat(), FakeTavily()
    ctx = make_ctx(tmp_path, chat=chat, tavily=tav)

    async def both():
        return await asyncio.gather(qualify_firm(ctx, "Acme Advisors", "acmeadvisors.com"),
                                    qualify_firm(ctx, "Acme", "www.AcmeAdvisors.com"))

    a, b = run(both())
    assert sorted([a["status"], b["status"]]) == ["already_checked", "qualified"]
    assert tav.site_fetches == 1 and chat.structured_calls.count(FirmProfile) == 1
    assert len(ctx.qualified) == 1


def test_name_resolving_to_a_checked_domain_is_not_checked_again(tmp_path):
    tav = FakeTavily()
    ctx = make_ctx(tmp_path, tavily=tav)
    run(qualify_firm(ctx, "Acme", "acmeadvisors.com"))
    out = run(qualify_firm(ctx, "Acme Advisors"))
    assert out["status"] == "already_checked" and out["previous"] == "qualified" and tav.site_fetches == 1


def test_unresolved_name_and_empty_site(tmp_path):
    ctx = make_ctx(tmp_path)
    assert run(qualify_firm(ctx, "Nobody Capital"))["status"] == "unresolved"
    out = run(qualify_firm(ctx, "Empty", "emptysite.com"))
    assert out["status"] == "review" and out["reason"] == "no_site_content"


def test_criteria_state_filter(tmp_path):
    ctx = make_ctx(tmp_path, criteria=Criteria(states=["TX"], n=2))
    out = run(qualify_firm(ctx, "Acme", "acmeadvisors.com"))
    assert out == {**out, "status": "rejected", "reason": "outside_criteria:state:IL"}
    assert run(qualify_firm(ctx, "Beta", "betapartners.com"))["status"] == "qualified"


def test_extra_qualified_firms_are_surplus(tmp_path):
    ctx = make_ctx(tmp_path, criteria=Criteria(n=1))
    run(qualify_firm(ctx, "Acme", "acmeadvisors.com"))
    run(qualify_firm(ctx, "Beta", "betapartners.com"))
    assert [f["domain"] for f in ctx.qualified] == ["acmeadvisors.com"]
    assert [f["domain"] for f in ctx.surplus] == ["betapartners.com"]


def test_wrong_guessed_domain_falls_back_to_a_name_lookup(tmp_path):
    # Bug 1 (eval-20261202-205432): the model passed made-up domains; 30 of 145 checks ended "no_site_content".
    ctx = make_ctx(tmp_path)
    out = run(qualify_firm(ctx, "Acme Advisors", "acme-advisors.com"))
    assert out["status"] == "qualified" and out["domain"] == "acmeadvisors.com"
    rec = ctx.qualified[0]
    assert rec["given_domain"] == "acme-advisors.com" and rec["domain_source"] == "name_lookup"


def test_no_site_after_lookup_still_ends_in_review_and_says_so(tmp_path):
    ctx = make_ctx(tmp_path)
    out = run(qualify_firm(ctx, "Nobody Capital", "nobodycap.com"))
    assert out["status"] == "review" and out["reason"] == "no_site_content"
    rec = ctx.not_returned[0]
    assert rec["given_domain"] == "nobodycap.com" and rec["domain_source"] == "given_no_content_lookup_failed"


def test_same_firm_under_a_second_guessed_domain_is_not_checked_again(tmp_path):
    tav = FakeTavily()
    ctx = make_ctx(tmp_path, tavily=tav)
    run(qualify_firm(ctx, "Acme Advisors", "acmeadvisors.com"))
    out = run(qualify_firm(ctx, "Acme Advisors", "acme-advisors.com"))
    assert out["status"] == "already_checked" and tav.site_fetches == 1


def test_failure_releases_the_claim(tmp_path):
    tav = FakeTavily(fail=True)
    ctx = make_ctx(tmp_path, tavily=tav)
    try:
        run(qualify_firm(ctx, "Acme", "acmeadvisors.com"))
    except ConnectionError:
        pass
    assert "acmeadvisors.com" not in ctx.claims
