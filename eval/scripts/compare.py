"""Before vs after for the rerun inputs."""
import collections
import json
import sys
from pathlib import Path

before, after = Path(sys.argv[1]), Path(sys.argv[2])


def stats(run: Path) -> dict:
    r = json.loads((run / "results.json").read_text(encoding="utf-8"))
    ev = [json.loads(l) for l in open(run / "run.jsonl", encoding="utf-8")]
    reads = [x for x in ev if x["type"] == "tool_call" and x["tool"] in ("web_search", "read_page")]
    v = collections.Counter()
    nosite = guessed = lookups = recovered = guarded = size_unknown = 0
    for e in ev:
        if e["type"] == "note" and e.get("step") == "given_domain_empty":
            lookups += 1
        if e["type"] != "verdict":
            continue
        v[e["status"]] += 1
        if e.get("reason") == "no_site_content":
            nosite += 1
        if e.get("reason") == "headcount_unknown_for_size_limit":
            size_unknown += 1
        if e.get("domain_source") == "name_lookup" and e.get("given_domain"):
            recovered += 1
        guarded += sum(1 for q in e.get("evidence") or [] if q.get("guard"))
        dom = e.get("given_domain") or e.get("domain")
        if dom and not any(dom in json.dumps(x.get("output", "")) for x in reads if x["seq"] < e["seq"]):
            guessed += 1
    s = r["stats"]
    return {"result": f"{r['returned']}/{r['n']}", "stop": r["stop_reason"], "checks": sum(v.values()),
            "qualified": v["qualified"], "no_site": nosite, "guessed": guessed, "lookups": lookups,
            "recovered": recovered, "size_unknown": size_unknown, "guarded_quotes": guarded,
            "secs": round(s["seconds"]), "credits": s["tavily_credits_estimated"],
            "firms": [f"{f['name']} ({f.get('headcount') or 'size ?'})" for f in r["firms"]]}


tot = collections.Counter()
for run in sorted(p for p in after.iterdir() if p.is_dir()):
    b, a = stats(before / run.name), stats(run)
    print(f"\n== {run.name}")
    for k in ("result", "stop", "checks", "qualified", "no_site", "guessed", "lookups", "recovered", "size_unknown",
              "guarded_quotes", "secs", "credits"):
        print(f"  {k:15} {str(b[k]):22} -> {a[k]}")
        if isinstance(a[k], int):
            tot[("before", k)] += b[k]
            tot[("after", k)] += a[k]
    print("  firms before:", b["firms"])
    print("  firms after: ", a["firms"])
print("\nTOTALS")
for k in ("checks", "qualified", "no_site", "guessed", "lookups", "recovered", "size_unknown", "guarded_quotes", "secs", "credits"):
    print(f"  {k:15} {tot[('before', k)]:6} -> {tot[('after', k)]}")
