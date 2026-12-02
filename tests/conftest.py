"""Fakes for the model and Tavily. No test touches the network."""
from __future__ import annotations

import copy
import socket
from typing import Any, Callable

import pytest
from langchain_core.messages import AIMessage

from scout import settings
from scout.schemas import Criteria, DomainChoice, Evidence, FirmProfile

USAGE = {"input_tokens": 100, "output_tokens": 20, "total_tokens": 120}

ACME = ("Acme Advisors is an independent M&A advisory firm serving the lower middle market. " * 5
        + "Contact: 100 Wacker Dr, Chicago, IL 60601. Call (312) 555-0100. Our team of 12 professionals.")
BETA = ("Beta Partners is a boutique investment bank advising founder-owned companies. " * 5
        + "Office: 200 Main St, Austin, TX 78701.")
ZETA = "Zeta Capital is a private equity fund. " * 20 + "Boston, MA 02110"
LIST_PAGE = "Top boutique banks in the Midwest. Acme Advisors (acmeadvisors.com). Beta Partners (betapartners.com). " * 5


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    real_connect = socket.socket.connect

    def guard(self, address, *a, **k):
        # asyncio on Windows connects a loopback socket pair internally; anything else is a real network call
        host = address[0] if isinstance(address, tuple) else str(address)
        if host not in ("127.0.0.1", "::1", "localhost"):
            raise RuntimeError("tests must not open network connections")
        return real_connect(self, address, *a, **k)
    monkeypatch.setattr(socket.socket, "connect", guard)
    monkeypatch.setattr(settings, "chat_model", lambda role: (_ for _ in ()).throw(RuntimeError("use a fake chat")))
    monkeypatch.setattr(settings, "tavily_client", lambda: (_ for _ in ()).throw(RuntimeError("use a fake tavily")))


def make_cfg(**caps) -> dict[str, Any]:
    cfg = copy.deepcopy(settings.cfg())
    cfg["budget"].update(caps)
    return cfg


def ai(text: str = "", calls: list[tuple[str, dict]] | None = None, usage: dict | None = USAGE) -> AIMessage:
    tc = [{"name": n, "args": a, "id": f"call_{i}_{n}", "type": "tool_call"} for i, (n, a) in enumerate(calls or [])]
    return AIMessage(content=text, tool_calls=tc, usage_metadata=usage)


def profile_for(prompt: str) -> FirmProfile:
    first = prompt.split("\n")[0]
    if "acmeadvisors.com" in first:
        return FirmProfile(firm_name="Acme Advisors", firm_type="ma_advisory", hq_country="US", hq_state="IL",
                           hq_city="Chicago", headcount_min=12, headcount_max=12, confidence="high",
                           evidence=[Evidence(field="firm_type", quote="independent M&A advisory firm serving the lower middle market"),
                                     Evidence(field="hq", quote="100 Wacker Dr, Chicago, IL 60601")])
    if "betapartners.com" in first:
        return FirmProfile(firm_name="Beta Partners", firm_type="boutique_investment_bank", hq_country="US",
                           hq_state="TX", hq_city="Austin", confidence="high",
                           evidence=[Evidence(field="firm_type", quote="boutique investment bank advising founder-owned companies"),
                                     Evidence(field="hq", quote="200 Main St, Austin, TX 78701")])
    return FirmProfile(firm_name="Zeta Capital", firm_type="private_equity_or_vc", hq_country="US", hq_state="MA",
                       confidence="high", evidence=[Evidence(field="firm_type", quote="Zeta Capital is a private equity fund")])


def judge(schema, messages):
    if schema is DomainChoice:
        return DomainChoice(index=0)
    return profile_for(messages[1][1])


class FakeChat:
    """The agent role pops scripted AIMessages; the judge role answers structured calls with `handler`."""

    def __init__(self, script: list[Any] | None = None, handler: Callable = judge, usage: dict | None = USAGE):
        self.script = list(script or [])
        self.handler = handler
        self.usage = usage
        self.structured_calls: list[type] = []
        self.seen: list[list] = []

    def bind_tools(self, tools):
        return self

    async def ainvoke(self, messages):
        self.seen.append(list(messages))
        if not self.script:
            return ai("nothing left to do")
        nxt = self.script.pop(0)
        if isinstance(nxt, Exception):
            raise nxt
        return nxt(messages) if callable(nxt) else nxt

    def with_structured_output(self, schema, **kw):
        outer = self

        class Runner:
            async def ainvoke(self, messages):
                outer.structured_calls.append(schema)
                return {"raw": AIMessage(content="", usage_metadata=outer.usage),
                        "parsed": outer.handler(schema, messages), "parsing_error": None}

        return Runner()


class FakeTavily:
    def __init__(self, sites: dict[str, str] | None = None, fail: bool = False):
        self.sites = sites if sites is not None else {"acmeadvisors.com": ACME, "betapartners.com": BETA, "zetacap.com": ZETA}
        self.fail = fail
        self.site_fetches = 0
        self.searches: list[str] = []
        self.extracts: list[str] = []

    async def search(self, query, **p):
        if self.fail:
            raise ConnectionError("tavily unavailable")
        dom = (p.get("include_domains") or [None])[0]
        if dom:
            self.site_fetches += 1
            if dom in self.sites:
                return {"results": [{"url": f"https://{dom}/about", "raw_content": self.sites[dom]}]}
            return {"results": []}
        self.searches.append(query)
        if '"Acme Advisors"' in query:
            return {"results": [{"url": "https://acmeadvisors.com/", "title": "Acme Advisors", "content": "x" * 300}]}
        if '"Nobody Capital"' in query:
            return {"results": []}
        return {"results": [{"url": "https://lists.example.org/top-boutiques", "title": "Top boutique banks",
                             "content": "A list of boutique banks. Email editor@lists.example.org"}]}

    async def extract(self, urls, **p):
        if self.fail:
            raise ConnectionError("tavily unavailable")
        url = urls[0]
        self.extracts.append(url)
        if "lists.example.org" in url:
            return {"results": [{"url": url, "raw_content": LIST_PAGE}]}
        return {"results": [], "failed_results": [{"url": url, "error": "not found"}]}


def make_ctx(tmp_path, criteria: Criteria | None = None, chat: FakeChat | None = None, tavily: FakeTavily | None = None,
             **caps):
    from scout.run import RunContext
    chat = chat or FakeChat()
    return RunContext(criteria or Criteria(n=2), tmp_path / "run", cfg=make_cfg(**caps),
                      chat_factory=lambda role: chat, tavily=tavily or FakeTavily())
