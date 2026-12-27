from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import plan_dag, to_mermaid

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="dag-smith", description="Deterministic CPM task DAG planner.")
    sub = p.add_subparsers(dest="cmd", required=True)
    pl = sub.add_parser("plan")
    pl.add_argument("path")
    pl.add_argument("--mermaid", action="store_true")
    args = p.parse_args(argv)
    tasks = json.loads(Path(args.path).read_text(encoding="utf-8"))
    plan = plan_dag(tasks)
    print(to_mermaid(tasks, plan) if args.mermaid else json.dumps(plan, indent=2))
    return 0
