# Example logs

Real runs, copied from `runs/` (which is not committed). Each run folder has:

- `report.md`: the run written out for reading: input, plan, each step with its input and result, verdicts with quotes, cost
- `run.jsonl`: the raw log, one event per line
- `results.json`: firms returned, firms checked but not returned, totals

The raw page text (`pages/`) and raw Tavily responses (`tavily/`) are left out: they are third-party web content. Links to them in a `report.md` will not open here. Emails and phone numbers were redacted before anything was logged.

## Folders

| Folder | What it is |
|---|---|
| `eval-20261202-205432-before/` | **The "before" evaluation.** 20 inputs, code tagged `phase1`, model `glm-5.3-flash` on CrowLLM. `summary.csv` has one row per input |
| `eval-20261203-002108-after/` | **The "after" rerun.** The 8 inputs most affected by the two fixes and the evidence guard, same model |
| `debug/crowllm-nemotron-tool-results-dropped-ny-small-3/` | A discarded first eval attempt: the gateway never passed search results back to the model, so it repeated the same searches every turn |
| `debug/glm47-free-null-answer-ny-any-3/` | Free GLM 4.7: the domain picker answered `"index": "null"` (text, not a number), see `raw_output` in `run.jsonl` |
| `debug/phase1-first-run-none-answer-il/` | The first live Phase 1 run (OpenRouter, Nemotron): the classifier wrote `"None"` as text in 9 of 11 checks |

## Where to look

| To see | Open |
|---|---|
| A complete run, start to end | `eval-20261202-205432-before/tx-any-3/report.md` |
| Bug 1 (guessed website addresses): a dead end | `eval-20261202-205432-before/ny-8/report.md`: 7 checks end "no_site_content" |
| Bug 1 fixed: the name lookup | `eval-20261203-002108-after/ca-any-3/report.md`: "meritagepartners.com gave no site; looked up by name: meritage-partners.com" |
| Bug 2 (size limit not enforced) | `eval-20261202-205432-before/us-tiny-2/results.json`: Raincatcher returned for "at most 10 people" with no size |
| Bug 2 fixed | `eval-20261203-002108-after/us-tiny-2/report.md`: firms held with `headcount_unknown_for_size_limit` |
| The evidence guard | `eval-20261203-002108-after/il-any-3/report.md`: "no: gives no number" in the evidence tables |
| A weak quote the guard would stop | `eval-20261202-205432-before/il-any-3/results.json`: Caber Hill's HQ quote "He resides in Chicago" |

## Recounting the numbers

```powershell
python eval/scripts/analyze.py examples/eval-20261202-205432-before
python eval/scripts/compare.py examples/eval-20261202-205432-before examples/eval-20261203-002108-after
```
