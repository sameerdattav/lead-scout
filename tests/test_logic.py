"""Decision rules and text helpers. Ported from lead-gen tests/test_logic.py (leader and routing tests removed)."""
import pytest

from scout import settings
from scout.decide import apply_criteria, criteria_cfg, decide, denylisted, verify_evidence
from scout.schemas import Criteria, Evidence, FirmProfile
from scout.textutil import (
    chunk_text, find_us_states, is_us_country, match_score, normalize_domain, norm_text, quote_in_text, state_code,
)

CFG = settings.cfg()


def test_normalize_domain():
    assert normalize_domain("https://www.Acme-Partners.com/about?x=1") == "acme-partners.com"
    assert normalize_domain("blog.firm.com") == "firm.com"
    assert normalize_domain("https://firm.co.uk/x") == "firm.co.uk"
    assert normalize_domain("") == ""


def test_quote_verification():
    page = norm_text("We are a boutique investment bank headquartered in Chicago, IL 60601.")
    assert quote_in_text("boutique investment bank headquartered in Chicago", page)
    assert not quote_in_text("boutique bank headquartered in Boston", page)
    assert not quote_in_text("short", page)


def test_us_address_and_country():
    assert find_us_states("Our office: 1 Park Ave, New York, NY 10016. Call us.") == {"NY"}
    assert find_us_states("221B Baker Street, London NW1 6XE") == set()
    assert is_us_country("USA") is True and is_us_country("United Kingdom") is False and is_us_country(None) is None
    assert state_code("texas") == "TX" and state_code("Narnia") is None


def test_chunking_caps():
    chunks = chunk_text("\n\n".join(["para " * 200] * 40), 5000, 3)
    assert len(chunks) == 3 and all(len(c) < 8000 for c in chunks)


def test_denylist():
    assert denylisted("Goldman Sachs", "", CFG)
    assert denylisted("Acme", "evercore.com", CFG)
    assert denylisted("Piper Sandler & Co.", "x.com", CFG)
    assert not denylisted("Citizens Advisory Partners", "citizensadvisory.com", CFG)


def test_match_score():
    assert match_score("Acme Partners LLC", "acmepartners.com") >= 0.8
    assert match_score("Acme Partners", "acme.com") >= 0.8
    assert match_score("Acme Partners", "zebracorp.com") < 0.5


TEXT = "Acme is an independent M&A advisory firm serving the lower middle market. Office: 100 Wacker Dr, Chicago, IL 60601."
PAGES = {"https://acme.com/about": TEXT}


def _profile(**kw):
    base = dict(firm_name="Acme Advisors", firm_type="ma_advisory", hq_country="US", hq_state="IL",
                hq_city="Chicago", headcount_min=15, headcount_max=25, confidence="high",
                evidence=[Evidence(field="firm_type", quote="independent M&A advisory firm serving the lower middle market"),
                          Evidence(field="hq", quote="Chicago, IL 60601")])
    base.update(kw)
    return FirmProfile(**base)


def _decide(p, text=TEXT, cfg=CFG):
    _, ok = verify_evidence(p, {"https://acme.com/about": text})
    return decide(p, ok, text, cfg)


def test_evidence_names_the_page_it_was_found_on():
    pages = {"https://acme.com/": "Welcome to Acme.", "https://acme.com/about": TEXT}
    items, ok = verify_evidence(_profile(), pages)
    assert ok == {"firm_type", "hq"}
    assert {i["source_url"] for i in items} == {"https://acme.com/about"}


def test_decide_qualifies_good_firm():
    assert _decide(_profile()) == ("qualified", "ok")


def test_decide_rejects():
    assert _decide(_profile(firm_type="private_equity_or_vc"))[0] == "rejected"
    assert _decide(_profile(headcount_max=5000))[0] == "rejected"
    uk = "Independent M&A advisory firm serving the lower middle market. Office: 1 Baker Street, London W1U 3BW, United Kingdom."
    p = _profile(hq_country="United Kingdom", hq_state=None, hq_city="London",
                 evidence=[Evidence(field="firm_type", quote="Independent M&A advisory firm serving the lower middle market"),
                           Evidence(field="hq", quote="1 Baker Street, London W1U 3BW, United Kingdom")])
    assert _decide(p, uk) == ("rejected", "hq_outside_us:United Kingdom")


def test_decide_review_when_uncertain():
    assert _decide(_profile(headcount_max=400))[0] == "review"
    assert _decide(_profile(confidence="low"))[0] == "review"
    assert _decide(_profile(firm_type="business_broker"))[0] == "review"
    fake = _profile(evidence=[Evidence(field="firm_type", quote="we are the world's greatest bank of all time")])
    assert _decide(fake)[0] == "review"  # an invented quote never auto-qualifies
    no_hq = _profile(hq_country=None, hq_state=None, hq_city=None)
    assert _decide(no_hq, "Acme is an independent M&A advisory firm serving the lower middle market.")[0] == "review"


def test_criteria_headcount_narrows_the_rules():
    cfg = criteria_cfg(CFG, Criteria(max_headcount=20))
    assert _decide(_profile(headcount_max=25), cfg=cfg) == ("review", "headcount_25_over_20")
    assert criteria_cfg(CFG, Criteria(max_headcount=900))["icp"]["max_headcount"] == 200  # never widens


def test_size_limit_needs_a_known_and_quoted_headcount():
    # Bug 2 (eval-20261202-205432): in ny-small-3 (<= 25) and us-tiny-2 (<= 10) all 5 returned firms had no known size.
    cfg = criteria_cfg(CFG, Criteria(max_headcount=25))
    assert _decide(_profile(headcount_min=None, headcount_max=None), cfg=cfg) == ("review", "headcount_unknown_for_size_limit")
    unquoted = decide(_profile(headcount_max=12), {"firm_type", "hq"}, "", cfg)
    assert unquoted == ("review", "headcount_unknown_for_size_limit")
    quoted = _profile(headcount_min=12, headcount_max=12,
                      evidence=_profile().evidence + [Evidence(field="headcount", quote="team of 12 professionals")])
    assert _decide(quoted, text=TEXT + " Our team of 12 professionals.", cfg=cfg) == ("qualified", "ok")


def test_without_a_size_limit_unknown_headcount_still_passes():
    assert _decide(_profile(headcount_min=None, headcount_max=None))[0] == "qualified"


def test_apply_criteria():
    c = Criteria(states=["texas", "NY"], firm_types=["ma_advisory", "boutique_investment_bank"])
    assert c.states == ["NY", "TX"]
    assert apply_criteria("qualified", "ok", _profile(hq_state="IL"), c) == ("rejected", "outside_criteria:state:IL")
    assert apply_criteria("qualified", "ok", _profile(hq_state="Texas"), c) == ("qualified", "ok")
    assert apply_criteria("qualified", "ok", _profile(hq_state=None), c) == ("review", "outside_criteria:state_unknown")
    assert apply_criteria("qualified", "ok", _profile(firm_type="capital_advisory", hq_state="NY"), c) == (
        "rejected", "outside_criteria:type:capital_advisory")
    assert apply_criteria("review", "hq_unverified", _profile(), c) == ("review", "hq_unverified")


def test_criteria_validation():
    with pytest.raises(ValueError):
        Criteria(states=["Narnia"])
    with pytest.raises(ValueError):
        Criteria(firm_types=[])
