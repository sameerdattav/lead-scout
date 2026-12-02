# Lead scout: design

Status: approved 2026-12-02 and built (Phase 1). Changed after approval: the model provider is OpenRouter, not Gemini.
Date: 2026-12-02

## 1. Intent

An intern assessment asks for an agent that retrieves data, reaches an outcome stated up front, writes a log a stranger can follow, and is then improved from its own logs. What gets read is the debugging trail and the reasons for each design choice, so the agent stays small and the logs and the explanations carry the weight.

The agent is a lead finder, built on the discovery and qualification work already done in `lead-gen` (the BotiqueDealAi project). It finds US boutique investment banks and M&A advisors that match search criteria, so it starts from criteria, not from a list of domains.

## 2. Outcome statement (fixed before any code)

> Given search criteria (country, firm types, maximum headcount) and a target of N firms, return up to N different firms, each with its website, headquarters and firm type backed by a quote found on that firm's own pages. Every returned firm passes the criteria. If fewer than N can be verified within the budget, return fewer and say why.

How it is checked:

| Check | By whom | What it proves |
|---|---|---|
| Every evidence quote is present in the stored page text | Code | Evidence was not invented |
| Evidence comes from the firm's own domain | Code | The page is the firm's, not a directory |
| No duplicate domains, no denylisted large banks, criteria fields satisfied | Code | The list obeys the stated rules |
| Returned firms are really independent US boutique advisors within the size limit | You, by opening each site, recorded in `eval/audit.csv` | Precision, which code cannot judge |
| Known good firms are found when the criteria match them (names only) | You | A rough recall signal |

The agent reports "partial" with a reason when it stops early. A short honest list counts as success; a padded list is a failure.

## 3. Goals, non-goals, anti-goals

Goals
- A real agent: the model chooses what to search, which pages to read, which firms to check and when to stop.
- Code, not the model, decides whether a firm qualifies.
- Complete run logs (section 6).
- Offline tests, a README that runs in three commands, and a small repo.

Non-goals
- Contact details, people's names, scoring, outreach, dashboards or a user interface.
- A database. The brief lists a database as one option among API, files and web. Local files are enough, and nothing in this design needs more.
- Matching the full lead-gen pipeline (n8n, Supabase, crawler, enrichment).

Anti-goals (a failure even if it technically works)
- A bug or feature chosen in advance and then "found" in the logs.
- An agent that looks bolted on: the loop must make decisions a fixed script could not.
- Real contact data or company-internal data in the submission.

## 4. Approaches considered

| Approach | Trade-off | Decision |
|---|---|---|
| A. Fixed pipeline (code builds queries, model labels results) | Predictable, closest to the current code, but a workflow, and the brief says agent | Rejected |
| B. One tool-choosing loop; qualification is a tool whose verdict is decided by code | A real agent with a trustworthy verdict, reuses tested rules | **Chosen** |
| C. Supervisor with parallel sub-researchers (as in the deep research tutorial) | More cost, more logs to explain, no clear gain for one list of firms | Rejected for Phase 1; a candidate only if logs show a need |
| D. Model decides everything including the verdict | Simplest loop, but the verdict cannot be checked | Rejected |

## 5. How it works

```
criteria + N
  → plan                 model writes the plan: search angles, stop rule (no tools)
  → loop                 model picks a tool → code runs it → result returns to the model
        web_search(query)       Tavily search; titles, URLs, snippets only
        read_page(url)          Tavily extract; full text stored locally, capped text returned
        qualify_firm(name, domain?)   fixed sub-pipeline, see below
        finish(reason)          stop
  → finalize             results.json, rejected list, report
```

`qualify_firm` reuses `lead-gen/agents/qualify_company.py` and `decide.py`: resolve the domain if missing, fetch the firm's own pages, classify with structured output, verify each quote against the fetched text, and apply the rules in `config/icp.yaml`. It returns qualified, review or rejected with the reason. Only this tool can put a firm on the final list; the model cannot declare one qualified.

What changes from `lead-gen`:
- The model now plays the part n8n played: it writes the queries and chooses the sources.
- The `extract_firms` step is dropped. The model reads list pages itself and proposes firm names. Names are not trusted: every firm is verified on its own site by `qualify_firm`.
- The leaders (people's names) extraction is removed. The outcome does not need it and it is personal data.
- The `known_domains` input (from Supabase) becomes an in-run set: a domain already seen in this run is not qualified twice.

Stop conditions, enforced in code and logged as `stop_reason`: N firms qualified; tool-call cap; token cap; time cap; three consecutive tool errors; the model calls `finish`.

Each tool result ends with a short progress line (qualified x of N, rejected by reason, searches used, budget left) so the model can decide without asking.

## 6. Logs

One folder per run, `runs/<run_id>/`:

| File | Content |
|---|---|
| `run.jsonl` | One event per line, written as it happens |
| `pages/` | Full text of every fetched page, for quote checks. Local only. |
| `results.json` | The returned firms, the rejected firms with reasons, run status |
| `report.md` | The same run rendered for a human, generated from `run.jsonl` |

Events in `run.jsonl`:
- `run_start`: criteria, N, caps, model names, code version.
- `plan`: the plan text.
- `model_call`: turn number, the one-sentence reason, tool calls requested, input and output tokens, latency.
- `tool_call`: tool, input, output exactly as the model saw it, duration, error if any, pointer to the stored page.
- `verdict`: firm, status, reason, each quote and whether it was found.
- `run_end`: final output, stop reason, totals for time, tokens per model, searches, pages and estimated Tavily credits.

Token counts come from the model's usage data. If a call does not report them the log says "unknown", not zero. Writing to `run.jsonl` goes through one writer, so parallel tool calls cannot interleave lines.

LangSmith is optional. If its environment variables are set, LangGraph sends traces there. The local files remain the record and the README does not require LangSmith.

## 7. Privacy

| Question | Answer |
|---|---|
| What the model sees | The criteria, search snippets, and capped text of public web pages |
| What the logs keep | Tool inputs and outputs as the model saw them, with email addresses and phone numbers redacted. Page text may contain people's names. |
| What stays on your machine | API keys, `runs/`, stored pages, the audit sheet. `runs/` is gitignored. |
| Who else receives data | Tavily gets queries and URLs; OpenRouter, and the provider serving the chosen model, get page text; LangSmith gets traces only if enabled |
| What gets committed | A small set of example runs, reviewed by hand before committing |

Because the model chooses URLs, `read_page` accepts only public http and https addresses and fetches through Tavily, so the request is not made from your machine. Page text is passed to the model as data inside delimiters, and the model has no tool that can send, write or post anything. Check the data-use terms of OpenRouter and of the provider behind the chosen model before stating them in the doc; some free models may log prompts.

## 8. Concurrency

| Runs in parallel | Why it is safe |
|---|---|
| Several runs (the evaluation set), capped | Separate folders, separate logs |
| Independent tool calls the model requests in one turn (searches, qualifications) | Capped by a limit on model calls and a Tavily rate limiter |

| Must not run in parallel | Why |
|---|---|
| Turns of the loop | Each turn depends on the previous results |
| Check-and-claim of a domain | Two parallel calls must not both qualify the same domain. The domain is claimed before any waiting happens. |
| Writes to `run.jsonl` and to the shared results | One writer |
| Stopping at N | Extra firms that finish after N is reached are recorded as surplus, not returned |

## 9. Model, tools, errors

- **Model:** any OpenRouter model that supports tool calling, through `langchain-openai` with OpenRouter's base URL. One key reaches many models, and the names are read from `SCOUT_MODEL` (the loop) and `JUDGE_MODEL` (classification). Gemini directly was the first plan; OpenRouter was chosen for one key across models. Local models were rejected because none is installed and setup would break the three-command README.
- **Framework:** LangGraph for the loop, because the existing graphs use it. A plain loop was considered; it is simpler but loses the reuse.
- **Retrieval:** Tavily only. n8n, a self-hosted crawler and Supabase were rejected to keep setup to two API keys.
- **Tool errors:** returned to the model as a structured error and logged. Rate limits and server errors get a limited retry with back-off. A failed qualification is recorded as an error, never as a rejection, so nothing disappears silently.
- **Bad model output:** a malformed tool call gets an error message back and counts toward the consecutive-error cap.

## 10. Tests (offline, no network, fake model and fake Tavily)

- Decision rules and quote checks: copied from `lead-gen/tests/test_logic.py` and the relevant parts of `test_graphs.py`.
- The loop with a scripted fake model: tool calls, results, stop conditions, caps.
- A tool error reaches the model and the log.
- Domain claim: two simultaneous requests for one domain qualify it once.
- Log completeness: every `tool_call` has an output, every run ends with `run_end`, redaction removes emails and phones.
- A regression test is added for the Phase 2 bug.

## 11. Evaluation inputs

At least 25 criteria sets in `eval/inputs.yaml`, written and committed before the first evaluation run. They vary: state, firm type, size limit, N (3 to 10), sector focus, a state with few firms, criteria that match almost nothing (to test the "partial" path), and wording that is deliberately ambiguous. `eval/audit.csv` is where you record, per returned firm, whether it is correct after opening its site.

Quota is a real constraint. Check the current Tavily and OpenRouter free allowances before the first full run, keep N small (3 to 5 for most inputs), and read the credit estimate in each `run_end`. The evaluation set is run twice (before and after the fix).

## 12. Phase 2 protocol

1. Tag the code `phase1` before the first evaluation run. Keep the logs and stored pages from that run.
2. Read the logs. Keep a findings note with dates. Choose the bug and the feature only from what the logs show.
3. The bug trail records: symptom, hypothesis, the log lines that confirmed or killed it, the fix, and fixes considered and rejected.
4. Re-run the same inputs after the fix and compare results, time and tokens.
5. The feature must cite log evidence (the step that costs most, the input that fails most, retrieval that repeats, or a guard the data needs).

Possible directions such as searching for dated triggers (new hires, new offices), caching, or a supervisor are watch items only. They become the feature only if the logs argue for it. If the first run shows too few problems, widen the inputs first; adding scope to manufacture problems is not allowed.

## 13. Repository

```
lead-scout/
  README.md  pyproject.toml  .env.example  .gitignore
  config/icp.yaml          rules, denylist, caps (from lead-gen discovery.yaml)
  scout/                   cli, agent, tools, qualify, decide, textutil, schemas,
                           runlog, redact, budget, settings
  eval/                    inputs.yaml, audit.csv, run_eval
  tests/
  examples/                two reviewed sample runs
  runs/                    gitignored
```

README, three commands: install (`uv sync`, or `pip install -e .`); copy `.env.example` to `.env` and add the Tavily and OpenRouter keys; run `scout run --state NY --max-headcount 100 --n 5`. The reviewer must supply their own free-tier keys.

## 14. Deliverables

- **Video (under 4 minutes):** outcome and criteria (30 s), a Phase 1 run with its log (1 min), the bug before and after (1 min), the feature (1 min), recap (30 s).
- **Google Doc (4 pages):** outcome and thought process; model, tools, retrieval, errors and tests; privacy and concurrency; the debug trail and feature evidence; where a coding assistant was used and what it got wrong. Each choice says what was chosen, what was rejected and why.
- **Repository:** as above.

## 15. Phase 1 is done when

- `scout run` returns firms with verified quotes for three different criteria sets.
- Logs contain every field in section 6, checked by tests.
- All tests pass offline.
- The README works from a clean clone.
- `eval/inputs.yaml` has at least 25 inputs and the audit sheet template exists.
- The code is tagged `phase1`.

## 16. Calls made for you (override any)

- No database; local files only.
- LangSmith optional and off by default.
- The extract-firms step and people's names are dropped.
- OpenRouter and Tavily, with model names read from the environment.
- N and the caps are set per run and logged.
- Only "qualified" firms count toward N. "Review" and "rejected" firms go in a separate list with reasons and never count.

## 17. Left to the builder

Exact prompt wording; the model names; the structure of the criteria file; the redaction patterns; how page text is capped before it reaches the model; the output format of `report.md`.

## 18. Needs you, not the builder

- Permission to reuse the `lead-gen` code if anyone else has rights to it. The reuse is disclosed in the doc.
- Your deadline, if it is under about three days.
- Hand-labelling the audit sheet and the known-good firm names. The assistant cannot be the judge of its own precision.
