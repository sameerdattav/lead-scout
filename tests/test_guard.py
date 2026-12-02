"""Evidence guard: a quote found on the page must also support the claim it is cited for.

Log evidence (eval-20261202-205432): Caber Hill Advisors qualified with the HQ quote "He resides in Chicago";
AGC Partners' Boston HQ was backed by "offices across the US and Europe"; team lists of names and phrases
like "Sell a Business" were accepted as proof.
"""
from scout.decide import decide, guard_quote, verify_evidence
from scout.schemas import Evidence, FirmProfile
from conftest import make_cfg

CFG = make_cfg()


def _p(**kw):
    base = dict(firm_name="Acme", firm_type="ma_advisory", hq_country="US", hq_state="IL", hq_city="Chicago",
                confidence="high", evidence=[])
    base.update(kw)
    return FirmProfile(**base)


def test_hq_quote_about_a_person_is_rejected():
    assert guard_quote("hq", "He resides in Chicago", _p()) is not None


def test_hq_quote_that_names_no_place_of_the_claim_is_rejected():
    p = _p(hq_city="Boston", hq_state="MA")
    assert guard_quote("hq", "With offices across the US and Europe, AGC's team brings global coverage", p) is not None


def test_hq_quotes_that_name_the_place_pass():
    assert guard_quote("hq", "Cleveland-based independent investment bank", _p(hq_city="Cleveland", hq_state="OH")) is None
    assert guard_quote("hq", "100 Wacker Dr, Chicago, IL 60601", _p()) is None
    assert guard_quote("hq", "headquartered in Illinois", _p(hq_city=None)) is None


def test_headcount_quote_needs_a_number():
    assert guard_quote("headcount", "Meet the Livingstone team.", _p()) is not None
    assert guard_quote("headcount", "Daniel Ripp President", _p()) is not None
    assert guard_quote("headcount", "Our team of 12 professionals", _p()) is None
    assert guard_quote("headcount", "a team of twelve bankers", _p()) is None


def test_firm_type_quote_needs_an_advisory_word():
    assert guard_quote("firm_type", "Sell a Business", _p()) is not None
    assert guard_quote("firm_type", "M&A Experts Serving the Middle Market", _p()) is None
    assert guard_quote("firm_type", "boutique investment bank advising founder-owned companies", _p()) is None


def test_guarded_quote_is_found_but_not_verified_and_says_why():
    text = "Caber Hill. He resides in Chicago. An independent M&A advisory firm for owners."
    p = _p(evidence=[Evidence(field="hq", quote="He resides in Chicago"),
                     Evidence(field="firm_type", quote="An independent M&A advisory firm for owners")])
    items, ok = verify_evidence(p, {"https://caber.com/about": text})
    hq = items[0]
    assert ok == {"firm_type"}
    assert hq["verified"] is False and hq["source_url"] == "https://caber.com/about" and hq["guard"]
    assert decide(p, ok, text, CFG) == ("review", "hq_unverified")
