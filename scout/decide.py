"""Deterministic qualification. The model labels and quotes; code decides. Pure functions.

`denylisted`, `verify_evidence` and `decide` come from lead-gen agents/decide.py (the leaders step is removed).
`apply_criteria` narrows the result to the run's criteria.
"""
from __future__ import annotations

import re
from typing import Any

from scout.schemas import Criteria, FirmProfile
from scout.textutil import (STATE_NAME_TO_CODE, domain_matches, find_us_states, is_us_country, norm_text,
                            quote_in_text, state_code)

_CONF = {"low": 0, "medium": 1, "high": 2}


def denylisted(name: str | None, domain: str, cfg: dict[str, Any]) -> str | None:
    deny = cfg["large_bank_denylist"]
    if domain_matches(domain, deny["domains"]):
        return f"large_bank_denylist:{domain}"
    n = norm_text(name or "")
    for bad in deny["names"]:
        b = norm_text(bad)
        if n == b or n.startswith(b + " ") or n.endswith(" " + b) or f" {b} " in f" {n} ":
            return f"large_bank_denylist:{bad}"
    return None


_PERSONAL = re.compile(r"\b(he|she|his|her|resides|lives|lived|born|grew up)\b", re.I)
_NUMBER = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|"
                     r"forty|fifty|dozen|dozens|hundred|hundreds)\b", re.I)
_ADVISORY = re.compile(r"invest|bank|m&a|merger|acqui|advis|capital|restructur|transaction|sell[- ]side|buy[- ]side|"
                       r"divest|recapitali|placement|turnaround|distress|exit", re.I)


def guard_quote(field: str, quote: str, profile: FirmProfile) -> str | None:
    """Why a quote found on the page still does not support its claim, or None if it does."""
    q = quote or ""
    if field == "hq":
        if _PERSONAL.search(q):
            return "describes a person, not the firm's office"
        code = state_code(profile.hq_state)
        places = [p for p in (profile.hq_city, profile.hq_state) if p]
        places += [n for n, c in STATE_NAME_TO_CODE.items() if c == code]
        low = q.lower()
        names_place = any(p.lower() in low for p in places if len(p) > 2)
        names_place = names_place or bool(code and re.search(rf"\b{code}\b", q)) or bool(find_us_states(q))
        return None if names_place else "does not name the claimed city, state or an address"
    if field == "headcount":
        return None if _NUMBER.search(q) else "gives no number"
    if field == "firm_type":
        return None if _ADVISORY.search(q) else "has no banking or advisory term"
    return None


def verify_evidence(profile: FirmProfile, pages: dict[str, str]) -> tuple[list[dict[str, Any]], set[str]]:
    """A quote is verified only if it literally appears on one of the fetched pages (named in source_url)
    and it supports its claim (guard_quote). A quote that fails the guard keeps its page and the reason."""
    normed = {url: norm_text(text) for url, text in pages.items()}
    items, ok = [], set()
    for e in profile.evidence:
        source = next((url for url, t in normed.items() if quote_in_text(e.quote, t)), None)
        item = {"field": e.field, "quote": e.quote, "verified": source is not None, "source_url": source}
        if source and (why := guard_quote(e.field, e.quote, profile)):
            item.update(verified=False, guard=why)
        items.append(item)
        if item["verified"]:
            ok.add(e.field)
    return items, ok


def decide(profile: FirmProfile, verified: set[str], source_text: str, cfg: dict[str, Any]) -> tuple[str, str]:
    """Return (status, reason). status is qualified | review | rejected."""
    icp = cfg["icp"]
    ftype = profile.firm_type

    if ftype in icp["reject_types"]:
        return "rejected", f"type:{ftype}"

    # Geography. Combine the model's verified claim with a deterministic street-address check.
    addr_states = find_us_states(source_text)
    llm_us = is_us_country(profile.hq_country)
    llm_state = state_code(profile.hq_state)
    us_by_address = bool(addr_states)
    if llm_us is False and "hq" in verified and not us_by_address:
        return "rejected", f"hq_outside_us:{profile.hq_country}"
    if llm_us is False and us_by_address:
        return "review", "hq_conflict:llm_non_us_but_us_address_on_site"
    us_confirmed = (llm_us is True and ("hq" in verified or (llm_state and llm_state in addr_states))) or (
        llm_us is None and us_by_address and len(addr_states) == 1
    )

    # Size.
    hc_max = profile.headcount_max if profile.headcount_max is not None else profile.headcount_min
    if hc_max is not None and hc_max >= icp["hard_reject_headcount"]:
        return "rejected", f"headcount_{hc_max}"

    if ftype in icp["review_types"]:
        return "review", f"type:{ftype}"
    if ftype not in icp["accept_types"]:
        return "review", f"type_unmapped:{ftype}"

    if not us_confirmed:
        return "review", "hq_unverified"
    if hc_max is not None and hc_max > icp["max_headcount"]:
        return "review", f"headcount_{hc_max}_over_{icp['max_headcount']}"
    if icp.get("size_limit_set") and (hc_max is None or "headcount" not in verified):
        return "review", "headcount_unknown_for_size_limit"
    if "firm_type" not in verified:
        return "review", "type_evidence_unverified"
    if _CONF[profile.confidence] < _CONF[icp["min_confidence"]]:
        return "review", f"confidence_{profile.confidence}"
    return "qualified", "ok"


def criteria_cfg(cfg: dict[str, Any], criteria: Criteria) -> dict[str, Any]:
    """The config with the run's headcount limit applied. Criteria only ever narrow the rules.
    A limit tighter than the default means size must be proven: an unknown headcount no longer passes."""
    icp = {**cfg["icp"], "max_headcount": min(cfg["icp"]["max_headcount"], criteria.max_headcount),
           "size_limit_set": criteria.max_headcount < cfg["icp"]["max_headcount"]}
    return {**cfg, "icp": icp}


def apply_criteria(status: str, reason: str, profile: FirmProfile, criteria: Criteria) -> tuple[str, str]:
    """A firm that passes the general rules must also match the run's state and firm-type criteria."""
    if status != "qualified":
        return status, reason
    if profile.firm_type not in criteria.firm_types:
        return "rejected", f"outside_criteria:type:{profile.firm_type}"
    if criteria.states:
        code = state_code(profile.hq_state)
        if code is None:
            return "review", "outside_criteria:state_unknown"
        if code not in criteria.states:
            return "rejected", f"outside_criteria:state:{code}"
    return status, reason
