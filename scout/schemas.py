"""Structured data: run criteria, the classifier's output, and the agent's tool arguments."""
from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator

from scout.textutil import state_code

FirmType = Literal[
    "boutique_investment_bank",
    "ma_advisory",
    "capital_advisory",
    "restructuring_advisory",
    "business_broker",
    "bulge_bracket_or_large_bank",
    "trading_or_brokerage",
    "equity_research",
    "hedge_fund_or_asset_manager",
    "private_equity_or_vc",
    "consulting_or_accounting_or_law",
    "software_or_data_vendor",
    "media_or_directory",
    "other_or_unclear",
]
ACCEPTABLE_TYPES = ["boutique_investment_bank", "ma_advisory", "capital_advisory", "restructuring_advisory"]


class Criteria(BaseModel):
    """What the user asks for. Country is fixed to the US by the outcome statement."""
    country: Literal["US"] = "US"
    states: list[str] = Field(default_factory=list, description="US state codes; empty means any state")
    firm_types: list[Literal["boutique_investment_bank", "ma_advisory", "capital_advisory", "restructuring_advisory"]] = (
        Field(default_factory=lambda: list(ACCEPTABLE_TYPES)))
    max_headcount: int = Field(default=200, ge=1, le=1000)
    sectors: list[str] = Field(default_factory=list, description="Search hint only, never a filter")
    n: int = Field(default=5, ge=1, le=25)

    @field_validator("states")
    @classmethod
    def _codes(cls, v: list[str]) -> list[str]:
        out = []
        for s in v:
            code = state_code(s)
            if not code:
                raise ValueError(f"unknown US state: {s!r}")
            out.append(code)
        return sorted(set(out))

    @field_validator("firm_types")
    @classmethod
    def _non_empty(cls, v: list[str]) -> list[str]:
        if not v:
            raise ValueError("firm_types must name at least one type")
        return v


# --- classifier output ----------------------------------------------------------------------------
class Evidence(BaseModel):
    field: Literal["firm_type", "hq", "headcount", "sectors"]
    quote: str = Field(description="Verbatim text copied from the provided pages")


class FirmProfile(BaseModel):
    firm_name: str
    firm_type: FirmType
    services: list[str] = Field(default_factory=list, description="e.g. sell-side M&A, buy-side M&A, capital raising")
    sectors: list[str] = Field(default_factory=list)
    hq_country: Optional[str] = Field(default=None, description="Country of the principal office, null if unknown")
    hq_state: Optional[str] = Field(default=None, description="US state of the principal office, null if unknown")
    hq_city: Optional[str] = None
    headcount_min: Optional[int] = Field(default=None, description="Only if stated or countable on the pages")
    headcount_max: Optional[int] = None
    confidence: Literal["high", "medium", "low"]
    evidence: list[Evidence] = Field(default_factory=list)
    reasoning: str = Field(default="", description="One or two sentences")


class DomainChoice(BaseModel):
    index: Optional[int] = Field(description="Index of the search result that is the firm's own website, or null")
    reason: str = ""


# --- tools the agent may call (bound to the model as schemas) ------------------------------------
class web_search(BaseModel):
    """Search the web. Returns titles, URLs and short snippets, not full pages."""
    query: str = Field(description="The search query")


class read_page(BaseModel):
    """Read one public web page, such as a directory, ranking list or press release. Returns its text."""
    url: str = Field(description="Full http or https URL")


class qualify_firm(BaseModel):
    """Check one firm against the criteria using its own website. Only this tool can add a firm to the results."""
    name: str = Field(description="Firm name as written where you found it")
    domain: Optional[str] = Field(default=None, description="The firm's own website domain, if you know it")


class finish(BaseModel):
    """Stop searching. Use when the target is met or further searching is unlikely to help."""
    reason: str = Field(description="One sentence: why you are stopping")


TOOL_SCHEMAS = [web_search, read_page, qualify_firm, finish]
