"""The agent's tools. Each call is checked against the budget, run, logged as one tool_call event, and
returned to the model as text that ends with a progress line."""
from __future__ import annotations

import ipaddress
import json
import time
from typing import Any
from urllib.parse import urlparse

from pydantic import ValidationError

from scout import schemas
from scout.qualify import qualify_firm
from scout.redact import redact
from scout.run import BudgetExhausted, RunContext
from scout.runlog import CURRENT_CALL
from scout.textutil import domain_matches, normalize_domain

SCHEMAS = {s.__name__: s for s in schemas.TOOL_SCHEMAS}


def check_url(url: str, cfg: dict[str, Any]) -> str | None:
    """None if the URL may be read; otherwise why not. Only public http(s) addresses by host name."""
    try:
        p = urlparse(url.strip())
    except ValueError:
        return "not a valid URL"
    if p.scheme not in ("http", "https"):
        return "only http and https URLs can be read"
    host = (p.hostname or "").lower()
    if not host:
        return "the URL has no host"
    try:
        ipaddress.ip_address(host)
        return "IP addresses are not allowed; use a public host name"
    except ValueError:
        pass
    if host == "localhost" or host.endswith((".localhost", ".local", ".internal", ".lan")) or "." not in host:
        return "only public host names are allowed"
    if domain_matches(normalize_domain(host), cfg["never_domains"]):
        return "this site is on the never-read list"
    return None


async def do_web_search(ctx: RunContext, query: str) -> str:
    lim = ctx.cfg["limits"]
    res = await ctx.tavily_call("search", query, search_depth="basic", max_results=lim["search_results"],
                                exclude_domains=list(ctx.cfg["never_domains"]))
    rows = []
    for i, r in enumerate(res.get("results", [])):
        snippet = " ".join((r.get("content") or "").split())[: lim["snippet_chars"]]
        rows.append(f"[{i}] {r.get('title', '').strip()}\n    {r.get('url')}\n    {redact(snippet)}")
    return "\n".join(rows) if rows else "No results."


async def do_read_page(ctx: RunContext, url: str) -> str:
    if why := check_url(url, ctx.cfg):
        raise ValueError(f"refused: {why}")
    res = await ctx.tavily_call("extract", [url], format="markdown")
    results = res.get("results") or []
    if not results or not results[0].get("raw_content"):
        failed = (res.get("failed_results") or [{}])[0].get("error", "no text returned")
        raise ValueError(f"could not read the page: {failed}")
    text = redact(results[0]["raw_content"])
    path = ctx.log.save_page(url, text)
    cap = ctx.cfg["limits"]["page_chars_to_model"]
    shown = text[:cap]
    note = f"\n[showing {len(shown)} of {len(text)} characters; stored as {path}]"
    return f'<page_text url="{url}">\n{shown}\n</page_text>{note}'


async def do_qualify(ctx: RunContext, name: str, domain: str | None = None) -> str:
    return json.dumps(await qualify_firm(ctx, name, domain), ensure_ascii=False)


def progress(ctx: RunContext) -> str:
    b = ctx.budget
    return (f"[progress] qualified {len(ctx.qualified)}/{ctx.criteria.n}; checked and not returned "
            f"{len(ctx.not_returned)}; searches left {b.remaining('web_search')}; page reads left "
            f"{b.remaining('read_page')}; qualify calls left {b.remaining('qualify_firm')}; tool calls left "
            f"{max(0, b.caps['max_tool_calls'] - b.tool_calls)}")


async def run_tool(ctx: RunContext, name: str, args: dict[str, Any], call_id: str | None = None) -> tuple[str, bool]:
    """Run one tool call. Returns (text for the model, is_error). Never raises.
    Events logged while it runs carry `call_id`, the id the model gave this call."""
    token = CURRENT_CALL.set(call_id)
    try:
        return await _run_tool(ctx, name, args)
    finally:
        CURRENT_CALL.reset(token)


async def _run_tool(ctx: RunContext, name: str, args: dict[str, Any]) -> tuple[str, bool]:
    t0 = time.monotonic()
    error: str | None = None
    out = ""
    try:
        schema = SCHEMAS.get(name)
        if schema is None:
            raise ValueError(f"unknown tool {name!r}; use one of {', '.join(SCHEMAS)}")
        try:
            parsed = schema.model_validate(args or {})
        except ValidationError as e:
            raise ValueError(f"bad arguments for {name}: {e.errors()[0].get('msg')}") from None
        if name == "finish":
            ctx.finish_reason = parsed.reason
            out = "Stopping."
        else:
            if cap := ctx.budget.allow_tool(name):
                out = f"Not run: the {cap} budget is used up. Use another tool or finish."
            else:
                ctx.budget.count_tool(name)
                if name == "web_search":
                    out = await do_web_search(ctx, parsed.query)
                elif name == "read_page":
                    out = await do_read_page(ctx, parsed.url)
                else:
                    out = await do_qualify(ctx, parsed.name, parsed.domain)
    except BudgetExhausted as e:
        error = f"budget used up: {e}"
    except Exception as e:  # noqa: BLE001  every failure goes back to the model and the log
        error = f"{type(e).__name__}: {e}"[:500]
        if name == "qualify_firm":
            ctx.errors.append({"name": (args or {}).get("name"), "domain": (args or {}).get("domain"),
                               "status": "error", "reason": error})
    text = (f"ERROR: {error}" if error else out) + "\n" + progress(ctx)
    ctx.log.event("tool_call", tool=name, input=args, output=text, seconds=round(time.monotonic() - t0, 2),
                  error=error)
    return text, error is not None
