"""Command line: `scout run`, `scout eval`, `scout report`."""
from __future__ import annotations

import argparse
import asyncio
import csv
import sys
from datetime import datetime
from pathlib import Path

import yaml

from scout import settings
from scout.agent import new_run_dir, run_scout
from scout.report import write_report
from scout.schemas import Criteria


def _list(s: str | None) -> list[str]:
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def _criteria(a: argparse.Namespace) -> Criteria:
    kw = {"states": _list(a.states), "max_headcount": a.max_headcount, "sectors": _list(a.sectors), "n": a.n}
    if a.types:
        kw["firm_types"] = _list(a.types)
    return Criteria(**kw)


def _print_result(res: dict, run_dir: Path) -> None:
    print(f"\nStatus: {res['status']} ({res['returned']} of {res['n']}), stop reason: {res['stop_reason']}")
    for i, f in enumerate(res["firms"], 1):
        found = sum(1 for e in f.get("evidence", []) if e.get("verified"))
        print(f"  {i}. {f['name']} | {f['website']} | {f.get('firm_type')} | {f.get('hq_city')}, {f.get('hq_state')}"
              f" | {found} quotes found on its pages")
    if res.get("shortfall"):
        print(f"Shortfall: {res['shortfall']}")
    s = res["stats"]
    print(f"Cost: {s['seconds']}s, {s['model_calls']} model calls, {s['tokens_total']} tokens"
          f" ({s['model_calls_without_token_counts']} calls without counts), {s['tool_calls']} tool calls,"
          f" ~{s['tavily_credits_estimated']} Tavily credits")
    print(f"Log: {run_dir / 'run.jsonl'}\nReport: {run_dir / 'report.md'}\nResults: {run_dir / 'results.json'}")


def cmd_run(a: argparse.Namespace) -> int:
    criteria = _criteria(a)
    run_dir = new_run_dir(Path(a.runs_dir), "-".join(criteria.states) or "us")
    print(f"Running with criteria {criteria.model_dump_json()}\nRun folder: {run_dir}")
    res = asyncio.run(run_scout(criteria, run_dir))
    _print_result(res, run_dir)
    return 0 if res["stop_reason"] != "crash" else 1


async def _eval(inputs: list[dict], out_dir: Path, concurrency: int) -> list[dict]:
    slots = asyncio.Semaphore(concurrency)

    async def one(item: dict) -> dict:
        async with slots:
            run_dir = out_dir / item["id"]
            print(f"start {item['id']}")
            res = await run_scout(Criteria(**item["criteria"]), run_dir, input_id=item["id"])
            print(f"done  {item['id']}: {res['status']} {res['returned']}/{res['n']} ({res['stop_reason']})")
            s = res["stats"]
            return {"id": item["id"], "status": res["status"], "returned": res["returned"], "n": res["n"],
                    "stop_reason": res["stop_reason"], "not_returned": len(res["not_returned"]),
                    "errors": len(res["errors"]), "seconds": s["seconds"], "model_calls": s["model_calls"],
                    "tokens_total": s["tokens_total"], "no_token_counts": s["model_calls_without_token_counts"],
                    "tool_calls": s["tool_calls"], "tavily_credits": s["tavily_credits_estimated"],
                    "run_dir": str(run_dir)}

    return await asyncio.gather(*(one(i) for i in inputs))


def cmd_eval(a: argparse.Namespace) -> int:
    with open(a.inputs, encoding="utf-8") as f:
        inputs = yaml.safe_load(f)["inputs"]
    if a.only:
        wanted = set(_list(a.only))
        inputs = [i for i in inputs if i["id"] in wanted]
    for i in inputs:
        Criteria(**i["criteria"])  # fail fast on a bad input before spending anything
    out_dir = Path(a.runs_dir) / f"eval-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    out_dir.mkdir(parents=True, exist_ok=True)
    conc = a.concurrency or settings.cfg()["concurrency"]["runs"]
    rows = asyncio.run(_eval(inputs, out_dir, conc))
    with open(out_dir / "summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\nSummary: {out_dir / 'summary.csv'}")
    return 0


def cmd_report(a: argparse.Namespace) -> int:
    print(write_report(Path(a.run_dir)))
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(prog="scout", description="Find US boutique investment banks and M&A advisors.")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="one run")
    r.add_argument("--states", help="comma-separated US states, e.g. NY,NJ (default: any)")
    r.add_argument("--types", help="comma-separated firm types (default: all four advisory types)")
    r.add_argument("--max-headcount", type=int, default=200)
    r.add_argument("--sectors", help="comma-separated sector hints, e.g. healthcare,software")
    r.add_argument("--n", type=int, default=5, help="how many firms to find")
    r.add_argument("--runs-dir", default=str(settings.ROOT / "runs"))
    r.set_defaults(func=cmd_run)

    e = sub.add_parser("eval", help="run every input in an inputs file")
    e.add_argument("inputs", nargs="?", default=str(settings.ROOT / "eval" / "inputs.yaml"))
    e.add_argument("--only", help="comma-separated input ids")
    e.add_argument("--concurrency", type=int)
    e.add_argument("--runs-dir", default=str(settings.ROOT / "runs"))
    e.set_defaults(func=cmd_eval)

    rp = sub.add_parser("report", help="rebuild report.md from a run's log")
    rp.add_argument("run_dir")
    rp.set_defaults(func=cmd_report)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    raise SystemExit(main())
