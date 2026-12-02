# Lead scout implementation plan

> For agentic workers: executed natively in this session (superpowers:executing-plans), task by task, tests first.

**Goal:** Build the Phase 1 lead-scout agent described in `docs/design.md`.

**Architecture:** A LangGraph loop (plan, then agent, then tools, repeated, then finalize) in which an OpenRouter model chooses among `web_search`, `read_page`, `qualify_firm` and `finish`. `qualify_firm` is a fixed sub-pipeline reused from `lead-gen` (resolve the domain, fetch the firm's own pages, classify, verify quotes, decide by rules). Every event goes to `runs/<run_id>/run.jsonl` through one writer.

**Tech stack:** Python 3.11+, langgraph, langchain-openai (OpenRouter base URL), tavily-python, pydantic, PyYAML, python-dotenv, pytest.

**Spec:** `docs/design.md`

## Global constraints

- Model provider: any OpenAI-compatible gateway (`LLM_BASE_URL`, `LLM_API_KEY`); OpenRouter by default, CrowLLM in use. Model names come from `SCOUT_MODEL` and `JUDGE_MODEL`, never hard-coded in logic.
- Retrieval: Tavily only (`TAVILY_API_KEY`).
- Only `qualify_firm` can add a firm to the result. Only `qualified` firms count toward N.
- Every log event is redacted (emails, phone numbers) before it is written. Page text is redacted before the model sees it and before it is stored, so quote checks run on the same text the model saw.
- No network access in tests.
- `runs/` and `.env` are gitignored.

## Review focus

1. The model returns no tool calls on its first turn (some free models do this). Expected: the run ends with stop reason `model_stopped` and a valid `results.json`, not a crash.
2. Two `qualify_firm` calls for the same domain in one turn. Expected: one is qualified, the other returns "already checked" at no cost.
3. A tool raises (Tavily 432, timeout). Expected: the model gets an error message, the log has `error`, and after 3 consecutive errors the run stops as `partial`.
4. The model passes `read_page` a non-public address (`http://localhost`, `file://`, an IP literal). Expected: refused without a fetch.
5. The model's usage data is missing. Expected: the log says tokens "unknown", never 0.

## File map

| File | Responsibility |
|---|---|
| `scout/settings.py` | `.env`, `config/icp.yaml`, chat model and Tavily client factories |
| `scout/textutil.py` | Copied from lead-gen: domains, names, quote check, US address check |
| `scout/schemas.py` | `Criteria`, `FirmProfile`, `Evidence`, `DomainChoice`, tool argument models |
| `scout/decide.py` | Copied from lead-gen (no leaders): `denylisted`, `verify_evidence`, `decide`; new `apply_criteria` |
| `scout/redact.py` | `redact(text)`, `redact_obj(obj)` |
| `scout/runlog.py` | `RunLog`: `event()`, `save_page()`, single writer |
| `scout/budget.py` | `Budget`: caps, counters, `exceeded()` |
| `scout/run.py` | `RunContext`: log, budget, criteria, claims, results, semaphores, `chat()` and `structured()` model wrappers that log `model_call` |
| `scout/qualify.py` | `qualify_firm(ctx, name, domain)` |
| `scout/tools.py` | The four tools, URL guard, progress line, dispatcher |
| `scout/agent.py` | LangGraph graph and `run_scout(criteria, ...)` |
| `scout/report.py` | `render_report(run_dir)` from `run.jsonl` |
| `scout/cli.py` | `scout run`, `scout eval`, `scout report` |
| `eval/inputs.yaml` | 25+ criteria sets |
| `eval/audit.csv` | Header only |

## Tasks

1. **Scaffold:** pyproject (entry point `scout = scout.cli:main`), `.gitignore`, `.env.example`, `config/icp.yaml` (lead-gen rules + `budget`, `limits`, `concurrency`), copy `textutil.py`, port `decide.py` and `schemas.py`, port `tests/test_logic.py` (leaders and routing tests dropped). Test: `pytest tests/test_logic.py` passes.
2. **Log, redaction, budget:** `tests/test_runlog.py`: emails and phones redacted in events; zip codes untouched; lines are valid JSON with `seq` increasing under 50 concurrent writers; `Budget.exceeded()` names the cap that was hit.
3. **Criteria:** `apply_criteria(status, reason, profile, criteria) -> (status, reason)`. Tests: wrong state gives `rejected / outside_criteria:state:TX`; type outside the list gives `rejected / outside_criteria:type:capital_advisory`; headcount over `max_headcount` gives `review` (as in lead-gen).
4. **qualify_firm:** `tests/test_qualify.py` with fake chat and fake Tavily: resolves a name and qualifies; rejects a PE fund; denylist short-circuits with no fetch; same domain twice in parallel qualifies once; each evidence item carries `source_url` of the page that contains the quote.
5. **Tools:** URL guard tests (localhost, private IP, `file:`, never-domains refused); tool error becomes an error result; progress line text.
6. **Agent loop:** `tests/test_agent.py` with a scripted fake model: plan event logged; stops at N; stops on `finish`; stops with `model_stopped` when the model returns no tool calls; stops on the tool-call cap; `results.json` and `run_end` always written; tokens "unknown" when usage is missing.
7. **CLI, report, README, eval inputs, live smoke test** on one criteria set with N=2.
