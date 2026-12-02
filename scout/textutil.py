"""Domain, name and text helpers. Pure functions, no I/O."""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from urllib.parse import urlparse

# Two-label public suffixes we might meet. US scope, so this stays short.
_SECOND_LEVEL = {"co.uk", "org.uk", "com.au", "co.in", "co.nz", "com.sg", "co.za", "com.br"}


def host_of(url_or_host: str) -> str:
    s = (url_or_host or "").strip().lower()
    if not s:
        return ""
    if "://" not in s:
        s = "http://" + s
    host = urlparse(s).hostname or ""
    return host.rstrip(".")


def normalize_domain(url_or_host: str) -> str:
    """Registrable domain: blog.firm.com and www.firm.com both become firm.com."""
    host = host_of(url_or_host)
    if host.startswith("www."):
        host = host[4:]
    labels = host.split(".")
    if len(labels) <= 2:
        return host
    if ".".join(labels[-2:]) in _SECOND_LEVEL:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])


def domain_matches(domain: str, domains: set[str] | list[str]) -> bool:
    """True if `domain` equals or is a subdomain of any entry."""
    d = domain.lower()
    return any(d == x or d.endswith("." + x) for x in domains)


def url_path(url: str) -> str:
    return urlparse(url if "://" in url else "http://" + url).path or "/"


_CORP_WORDS = {
    "llc", "inc", "lp", "llp", "ltd", "corp", "corporation", "co", "company", "the", "and",
}
_GENERIC_WORDS = {"partners", "capital", "advisors", "advisers", "advisory", "group", "securities",
                  "holdings", "associates", "company", "investment", "banking", "bank", "markets"}


def _tokens(name: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", name.lower().replace("&", " and "))


def name_slug(name: str, drop_generic: bool = False) -> str:
    drop = _CORP_WORDS | (_GENERIC_WORDS if drop_generic else set())
    return "".join(t for t in _tokens(name) if t not in drop)


def norm_name(name: str) -> str:
    return name_slug(name)


def norm_text(s: str) -> str:
    """Case, punctuation and whitespace insensitive form used for quote verification."""
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(re.findall(r"[a-z0-9$%]+", s.lower()))


def quote_in_text(quote: str, text_norm: str, min_len: int = 12) -> bool:
    """True when the quote appears in the (already normalised) source text.
    Guards against the model inventing evidence."""
    q = norm_text(quote)
    return len(q) >= min_len and q in text_norm


_US_STATES = (
    "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM "
    "NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY"
).split()
_US_ADDRESS = re.compile(
    r"\b[A-Z][A-Za-z.\-' ]{2,30},?\s+(" + "|".join(_US_STATES) + r")\.?,?\s+\d{5}(?:-\d{4})?\b"
)


def find_us_states(text: str) -> set[str]:
    """US states found in street-address-looking strings ('New York, NY 10022'). Deterministic
    cross-check on the LLM's headquarters claim."""
    return {m.group(1) for m in _US_ADDRESS.finditer(text)}


STATE_NAME_TO_CODE = {
    "alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR", "california": "CA", "colorado": "CO",
    "connecticut": "CT", "delaware": "DE", "district of columbia": "DC", "florida": "FL", "georgia": "GA",
    "hawaii": "HI", "idaho": "ID", "illinois": "IL", "indiana": "IN", "iowa": "IA", "kansas": "KS",
    "kentucky": "KY", "louisiana": "LA", "maine": "ME", "maryland": "MD", "massachusetts": "MA",
    "michigan": "MI", "minnesota": "MN", "mississippi": "MS", "missouri": "MO", "montana": "MT",
    "nebraska": "NE", "nevada": "NV", "new hampshire": "NH", "new jersey": "NJ", "new mexico": "NM",
    "new york": "NY", "north carolina": "NC", "north dakota": "ND", "ohio": "OH", "oklahoma": "OK",
    "oregon": "OR", "pennsylvania": "PA", "rhode island": "RI", "south carolina": "SC", "south dakota": "SD",
    "tennessee": "TN", "texas": "TX", "utah": "UT", "vermont": "VT", "virginia": "VA", "washington": "WA",
    "west virginia": "WV", "wisconsin": "WI", "wyoming": "WY",
}


def state_code(value: str | None) -> str | None:
    if not value:
        return None
    v = value.strip()
    if v.upper() in _US_STATES:
        return v.upper()
    return STATE_NAME_TO_CODE.get(v.lower())


def is_us_country(value: str | None) -> bool | None:
    """True/False if the value is clearly US / not US, None if unknown."""
    if not value or not value.strip():
        return None
    v = re.sub(r"[^a-z]", "", value.lower())
    if v in {"us", "usa", "unitedstates", "unitedstatesofamerica"}:
        return True
    return False


def chunk_text(text: str, size: int, max_chunks: int) -> list[str]:
    """Split on paragraph boundaries into chunks of roughly `size` chars."""
    if len(text) <= size:
        return [text]
    chunks: list[str] = []
    cur = ""
    for para in re.split(r"\n\s*\n", text):
        if cur and len(cur) + len(para) > size:
            chunks.append(cur)
            cur = ""
            if len(chunks) >= max_chunks:
                break
        cur += para + "\n\n"
        while len(cur) > size * 1.5:  # one giant paragraph
            chunks.append(cur[:size])
            cur = cur[size:]
            if len(chunks) >= max_chunks:
                break
    if cur and len(chunks) < max_chunks:
        chunks.append(cur)
    return chunks[:max_chunks]


def match_score(name: str, domain: str) -> float:
    label = domain.split(".")[0].replace("-", "") if domain else ""
    best = 0.0
    for drop in (False, True):
        slug = name_slug(name, drop_generic=drop)
        if not slug or not label:
            continue
        best = max(best, SequenceMatcher(None, slug, label).ratio())
        if len(slug) >= 4 and (slug in label or (len(label) >= 5 and label in slug)):
            best = max(best, 0.9)
    return best
