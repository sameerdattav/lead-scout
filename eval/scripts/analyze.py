"""Count what went wrong across an eval folder."""
import collections
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
C = collections.Counter
status, verdicts, reasons, perr, perr_fields, terr, cost_t, cost_s = C(), C(), C(), C(), C(), C(), C(), C()
truncated, raw_examples, dup_tav, firm_runs, weak = [], [], C(), collections.defaultdict(set), []
tav_total = tav_credits = 0
for run in sorted(p for p in root.iterdir() if p.is_dir()):
    ev = [json.loads(l) for l in open(run / "run.jsonl", encoding="utf-8")]
    res = json.loads((run / "results.json").read_text(encoding="utf-8"))
    status[(res["status"], res["stop_reason"])] += 1
    seen = C()
    for e in ev:
        t = e["type"]
        if t == "verdict":
            verdicts[e.get("status")] += 1
            reasons[str(e.get("reason"))] += 1
            firm_runs[e.get("domain")].add(run.name)
            if e.get("status") == "qualified":
                for q in e.get("evidence") or []:
                    f, quote = q.get("field"), str(q.get("quote", ""))
                    low = quote.lower()
                    if f == "headcount" and not any(ch.isdigit() for ch in quote):
                        weak.append((run.name, e.get("domain"), f, quote[:90]))
                    if f == "hq" and not any(ch.isdigit() for ch in quote) and len(quote) < 40:
                        weak.append((run.name, e.get("domain"), f, quote[:90]))
        elif t == "model_call":
            cost_t[e.get("purpose")] += (e.get("input_tokens") or 0) + (e.get("output_tokens") or 0)
            cost_s[e.get("purpose")] += e.get("seconds") or 0
            err = e.get("error")
            if err:
                kind = "parse" if err.startswith("parse failed") else "api"
                perr[(e.get("purpose"), kind, err.split("\n")[0][:70])] += 1
                if kind == "parse":
                    for line in err.split("\n"):
                        if line and not line.startswith(" ") and "validation error" not in line and not line.startswith("parse"):
                            perr_fields[(e.get("purpose"), line.strip()[:40])] += 1
                    if (e.get("output_tokens") or 0) >= 4000:
                        truncated.append((run.name, e["seq"], e.get("output_tokens")))
                    if len(raw_examples) < 6:
                        raw_examples.append((run.name, e["seq"], e.get("purpose"), err.replace("\n", " | ")[:260]))
        elif t == "tool_call" and e.get("error"):
            terr[(e["tool"], str(e["error"])[:90])] += 1
        elif t == "tavily":
            tav_total += 1
            tav_credits += e.get("credits") or 0
            key = json.dumps(e.get("request"), sort_keys=True)
            seen[key] += 1
            dup_tav[key] += 1
print("RUNS", dict(status))
print("VERDICTS", dict(verdicts))
print("REASONS", reasons.most_common(15))
print("MODEL ERRORS"); [print("  ", n, k) for k, n in perr.most_common(15)]
print("PARSE FIELDS"); [print("  ", n, k) for k, n in perr_fields.most_common(15)]
print("TRUNCATED (>=4000 out)", truncated)
print("RAW EXAMPLES"); [print("  ", x) for x in raw_examples]
print("TOOL ERRORS"); [print("  ", n, k) for k, n in terr.most_common(10)]
print("TOKENS BY PURPOSE", cost_t.most_common()); print("SECONDS BY PURPOSE", {k: round(v) for k, v in cost_s.most_common()})
rep = sum(n - 1 for n in dup_tav.values() if n > 1)
print(f"TAVILY calls {tav_total}, credits {tav_credits}, repeated identical requests {rep}")
print("  top repeats", [(n, k[:110]) for k, n in dup_tav.most_common(5) if n > 1])
multi = {d: sorted(r) for d, r in firm_runs.items() if len(r) > 1}
print(f"FIRMS checked in >1 run: {len(multi)} of {len(firm_runs)}", list(multi.items())[:8])
print("WEAK QUOTES on qualified firms", len(weak)); [print("  ", w) for w in weak[:15]]
