# Lead scout

An agent that finds US boutique investment banks and M&A advisors matching your criteria, and proves each one with quotes from the firm's own website.

**Outcome:** given search criteria (US states, firm types, maximum headcount) and a target of N firms, return up to N different firms. Each comes with its website, headquarters and firm type, backed by quotes found on that firm's own pages, and passes every criterion. If fewer than N can be proven within the budget, it returns fewer and says why.

![What Lead scout does: Tavily finds firms, the model qualifies them, code decides](docs/images/what-it-does.png)

## Run it in three commands

You need [uv](https://docs.astral.sh/uv/), a model gateway key and a [Tavily](https://app.tavily.com) key (the free plan is enough). The evaluation below used [CrowLLM](https://crowllm.com/docs) with the paid `glm-5.3-flash`, at 22k to 353k tokens per run (2.8M in total for the 28 runs here).

```powershell
uv sync --extra dev
copy .env.example .env      # then put your two keys in .env
uv run scout run --states CA --n 3
```

On macOS or Linux use `cp` instead of `copy`. Without uv: `python -m venv .venv`, activate it, then `pip install -e ".[dev]"`.

Example output (from `examples/eval-20261203-002108-after/ca-any-3`):

```text
Status: complete (3 of 3), stop reason: target_reached
  1. Takenaka Partners | https://takenakapartners.com | boutique_investment_bank | El Segundo, CA | 3 quotes found on its pages
  2. Bardi Co. | https://bardico.com | boutique_investment_bank | Los Angeles, CA | 9 quotes found on its pages
  3. Meritage Partners | https://meritage-partners.com | ma_advisory | Newport Beach, CA | 6 quotes found on its pages
Cost: 112.5s, 8 model calls, 35830 tokens (0 calls without counts), 7 tool calls, ~13 Tavily credits
```

Other gateways: any OpenAI-compatible one works. Leave `LLM_BASE_URL` empty for OpenRouter and set `SCOUT_MODEL` and `JUDGE_MODEL` to a model that supports tool calling. Free models work but are less reliable; see "What the logs showed" below.

## How it works

![The agent loop and what it runs on](docs/images/how-it-runs.png)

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

The model chooses what to search, what to read, which firms to check and when to stop. It cannot declare a firm qualified. `qualify_firm`:

1. finds the firm's website: the domain the model gave, or, if that gives no site, a search by the firm's name;
2. fetches the firm's own pages;
3. asks a model to classify the firm, citing verbatim quotes;
4. keeps a quote only if it is literally on the fetched pages **and** supports its claim (the evidence guard: an HQ quote must name the place and not describe a person, a headcount quote must give a number, a firm-type quote must use a banking or advisory term);
5. applies the rules in code (`scout/decide.py`, `config/icp.yaml`) and the run's criteria. With a size limit, the headcount must be known and quoted.

Only `qualified` firms count toward N. Code enforces the limits in `config/icp.yaml` (model calls, tool calls, searches, page reads, firm checks, tokens, time, consecutive errors). A run that hits one ends as `partial` with the reason.

## What every run logs

Each run writes a folder under `runs/` (not committed; `examples/` has copies):

| File | Content |
|---|---|
| `run.jsonl` | One event per line, written as it happens: `run_start` (input, caps, models, gateway, system prompt, code version), `plan`, `model_call` (stated reason, tool calls, tokens, seconds; the raw answer when it fails to parse), `tool_call` (input, the exact output the model saw, seconds, error), `tavily` (each web request and where its raw response is stored), `page_stored`, `verdict` (each quote, the page it was found on, and why it does or doesn't count), `run_end` (output, stop reason, time, tokens, Tavily credits) |
| `report.md` | The same log written out for a person to read |
| `results.json` | Returned firms, firms checked but not returned (with reasons), surplus, errors, totals |
| `pages/`, `tavily/` | Text of every fetched page and every raw Tavily response |

Emails and phone numbers are redacted before page text reaches the model, the page store or the log. A call whose provider sends no token counts is logged as `unknown`, never 0.

## What the logs showed (Phase 2)

We ran 20 varied inputs (`eval/inputs.yaml`): large and small states, firm-type and size filters, sector hints, several states, near-empty markets and a larger N. Result: 15 complete, 5 partial, 62 firms. Reading the logs found two bugs and argued for one feature:

| | What the logs showed | Change |
|---|---|---|
| **Bug 1** | 30 of 145 firm checks ended "no website content". All 30 used a website address the model typed from memory and had never seen; 16 of those addresses don't exist. The code trusted the given address and only searched by name when none was given | Fall back to a name search when a given address gives no site; record both addresses; also catch the same firm under a second address (`874d5b2`) |
| **Bug 2** | With "at most 25 people" or "at most 10", 3 of 5 returned firms had no known size and 2 had only a lower bound from counting a team page. Unknown size passed the limit | With a size limit, require a known, quoted headcount (`c82f2ca`) |
| **Feature: evidence guard** | Quotes counted as proof if they were on the page, whatever they said: "He resides in Chicago" was accepted as a firm's HQ | A quote must support its claim (`372f4f3`) |

Rerun of the 8 most affected inputs, same model:

| Measure | Before | After |
|---|---|---|
| "No website content" dead ends | 22 | 3 |
| Guessed addresses rescued by a name search | 0 | 9 |
| Firms held back for an unproven size | 0 | 9 |
| Quotes blocked by the guard | 0 | 52 |
| Firms found | 27 | 24 |
| Tavily credits | 153 | 187 |

Fewer firms, but each one proven. The logs, the bug trail and a guide to them are in [`examples/`](examples/README.md). To recount the numbers: `python eval/scripts/compare.py examples/eval-20261202-205432-before examples/eval-20261203-002108-after`.

Before settling on the model, the logs also caught two provider problems, kept in `examples/debug/`: one gateway silently dropped tool results for Nemotron (the agent repeated its first searches forever), and two free models wrote `"None"` / `"null"` as text where a number belonged.

## Options

```text
scout run --states NY,NJ --types ma_advisory,restructuring_advisory --max-headcount 50 --sectors healthcare --n 5
scout eval                          # every input in eval/inputs.yaml, 3 at a time
scout eval --only ny-any-3,wy-2
scout eval --resume runs/eval-<ts>  # rerun inputs that stopped on a provider error (rate limit, outage)
scout report runs/<run>             # rebuild report.md from run.jsonl
uv run pytest                       # offline tests; no network, no keys needed
```

Firm types: `boutique_investment_bank`, `ma_advisory`, `capital_advisory`, `restructuring_advisory`. Sectors are a search hint, not a filter.

## Privacy

- The model sees the criteria, search snippets and capped text of public web pages. Nothing about you.
- Tavily receives search queries and URLs. The model gateway (`LLM_BASE_URL`) and the provider serving the model receive page text. Some free models may log prompts.
- Keys, `runs/` and stored pages stay on your machine. `examples/` contains logs only, without raw page text.
- `read_page` accepts only public http(s) host names and fetches through Tavily, so the model cannot make your machine request a local address. Page text is passed to the model as data, and no tool can send, post or write anything outside `runs/`.

## Known limits

- **Results vary from run to run.** The model finds different firms each time; compare counts over several runs.
- **Size limits return fewer firms.** Small firms rarely publish a headcount, so `--max-headcount` below 200 often ends partial.
- **The name search can pick a similar-named firm** (seen once: an Australian site). Such a firm still has to pass every check; that one did not.
- **The guard checks wording, not meaning.** A quote that names the right city from a person's biography still passes.
- **The firm-check budget is fixed at 15**, which is too few for N = 8 or more: about 43% of checks qualify.
- **The stop reason says `model_finished` when the model stopped because a budget ran out;** the `finish_reason` text says which. A slow last step can overrun the time cap.

## Repository

```text
scout/      agent.py (graph), tools.py, qualify.py, decide.py (rules + evidence guard), run.py (context,
            logged model calls), runlog.py, redact.py, budget.py, report.py, cli.py, schemas.py, settings.py
config/     icp.yaml: rules, domain lists, denylist, limits, budget, concurrency
eval/       inputs.yaml (20 criteria sets), scripts/ (recount results from run folders)
examples/   logs of the before evaluation, the after rerun and the debug runs
tests/      offline tests with a fake model and fake Tavily
docs/       design.md, plan.md, images/ (the two sketches above)
```

Tags: `phase1` is the code that produced the before evaluation; `phase2` adds the two fixes and the guard.

## How it was built

Written with Claude Code as a coding assistant; its mistakes are listed in the write-up.
