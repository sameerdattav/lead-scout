# Lead scout

An agent that finds US boutique investment banks and M&A advisors matching your criteria, and proves each one with quotes from the firm's own website.

**Outcome:** given search criteria (country, firm types, maximum headcount) and a target of N firms, return up to N different firms, each with its website, headquarters and firm type backed by a quote found on that firm's own pages. Every returned firm passes the criteria. If fewer than N can be verified within the budget, it returns fewer and says why.

## Run it in three commands

You need [uv](https://docs.astral.sh/uv/), a key for an OpenAI-compatible model gateway ([OpenRouter](https://openrouter.ai/keys) by default, or [CrowLLM](https://crowllm.com/docs) via `LLM_BASE_URL`) and a [Tavily](https://app.tavily.com) key. Free tiers work.

```powershell
uv sync --extra dev
copy .env.example .env      # then put your two keys in .env
uv run scout run --states IL --n 2
```

On macOS or Linux use `cp` instead of `copy`. Without uv: `python -m venv .venv`, activate it, then `pip install -e ".[dev]"`.

Example output:

```text
Status: complete (2 of 2), stop reason: target_reached
  1. Auctus Capital Partners | https://auctuscapitalinc.com | boutique_investment_bank | Chicago, IL | 6 quotes found on its pages
  2. Livingstone Partners | https://livingstonepartners.com | boutique_investment_bank | Chicago, IL | 6 quotes found on its pages
Cost: 128.7s, 17 model calls, 94750 tokens (0 calls without counts), 16 tool calls, ~19 Tavily credits
```

## Options

```text
scout run --states NY,NJ --types ma_advisory,restructuring_advisory --max-headcount 50 --sectors healthcare --n 5
scout eval                      # every input in eval/inputs.yaml, one run at a time
scout eval --only ny-any-3,wy-2
scout eval --resume runs/eval-<ts>  # rerun inputs that stopped on a provider error (rate limit, outage)
scout report runs/<run>         # rebuild report.md from run.jsonl
uv run pytest                   # offline tests; no network, no keys needed
```

Firm types: `boutique_investment_bank`, `ma_advisory`, `capital_advisory`, `restructuring_advisory`. Sectors are a search hint, not a filter.

## How it works

```text
criteria + N
  → plan        the model writes its search plan (logged)
  → loop        the model picks a tool, code runs it, the result goes back to the model
       web_search(query)           Tavily search: titles, URLs, snippets
       read_page(url)              Tavily extract: a list page or press release
       qualify_firm(name, domain)  fixed check of one firm (below)
       finish(reason)
  → finalize    results.json, run_end, report.md
```

The model chooses what to search, what to read, which firms to check and when to stop. It cannot declare a firm qualified. `qualify_firm` fetches the firm's own pages, asks a model to classify the firm with verbatim quotes, keeps only quotes that are literally on the fetched pages, and then applies rules in code (`scout/decide.py`, `config/icp.yaml`). Only `qualified` firms count toward N.

Code enforces the limits in `config/icp.yaml` (model calls, tool calls, searches, page reads, tokens, time, consecutive errors). A run that hits one ends as `partial` with the reason.

## Logs

Every run writes a folder under `runs/` (gitignored):

| File | Content |
|---|---|
| `run.jsonl` | One event per line, written as it happens: `run_start` (input, caps, models, system prompt, code version), `plan`, `model_call` (stated reason, tool calls, tokens, seconds), `tool_call` (input, the exact output the model saw, seconds, error), `page_stored`, `verdict` (each quote and the page it was found on), `run_end` (output, stop reason, time, tokens, Tavily credits) |
| `report.md` | The same log rendered for reading |
| `results.json` | Returned firms, firms checked but not returned (with reasons), surplus, errors, totals |
| `pages/` | Text of every fetched page, used for quote checks |

Email addresses and phone numbers are redacted before page text reaches the model, the page store or the log. A call whose provider sends no token counts is logged as `unknown`, never 0.

Optional: set `LANGSMITH_TRACING=true` and `LANGSMITH_API_KEY` in `.env` to also send traces to LangSmith. The local files remain the record.

## Privacy

- The model sees the criteria, search snippets and capped text of public web pages.
- Tavily receives search queries and URLs. The model gateway (`LLM_BASE_URL`) and the provider serving the chosen model receive page text. Some free models may log prompts.
- Keys, `runs/` and stored pages stay on your machine.
- `read_page` accepts only public http(s) host names and fetches through Tavily, so the model cannot make your machine request a local address. Page text is passed to the model as data, and no tool can send, post or write anything outside `runs/`.

## Limits to know

- **Free-tier quota.** One run with N=2 used 17 model calls. OpenRouter's free tier allows 50 free-model requests a day, too few for the 20-input evaluation. CrowLLM's free plan limits calls per minute instead ("a handful"); a 429 is retried with backoff. Tavily's free plan gives 1,000 credits a month; the same run used about 19.
- **Free models vary.** Change `SCOUT_MODEL` and `JUDGE_MODEL` in `.env` to any model your gateway lists that supports tool calling. Each `run_start` records the model names and `llm_base_url`.

## Repository

```text
scout/      agent.py (graph), tools.py, qualify.py, decide.py, run.py (context, logged model calls),
            runlog.py, redact.py, budget.py, report.py, cli.py, schemas.py, settings.py, textutil.py
config/     icp.yaml: rules, domain lists, denylist, limits, budget, concurrency
eval/       inputs.yaml (20 criteria sets), audit.csv (hand check of returned firms)
tests/      offline tests with a fake model and fake Tavily
docs/       design.md, plan.md
```

## Credits

The qualification rules, quote check and text helpers are adapted from my earlier `lead-gen` project. The plan-then-tool-loop shape follows the researcher agent in LangChain's "deep research from scratch" tutorial.
