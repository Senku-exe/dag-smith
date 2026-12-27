from __future__ import annotations

from collections import deque
from typing import Dict, List

def plan_dag(tasks: List[dict]) -> dict:
    """tasks: [{"id": str, "duration": float, "deps": [str, ...]}]"""
    by_id: Dict[str, dict] = {t["id"]: t for t in tasks}
    adj: Dict[str, List[str]] = {t["id"]: [] for t in tasks}
    indeg: Dict[str, int] = {t["id"]: 0 for t in tasks}
    for t in tasks:
        for d in t.get("deps", []):
            if d not in by_id:
                raise ValueError(f"Unknown dependency {d!r} referenced by {t['id']!r}")
            adj[d].append(t["id"])
            indeg[t["id"]] += 1

    # Kahn topological sort
    q = deque(sorted(tid for tid, deg in indeg.items() if deg == 0))
    topo: List[str] = []
    while q:
        u = q.popleft()
        topo.append(u)
        for v in sorted(adj[u]):
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(topo) != len(tasks):
        raise ValueError("Cycle detected in task DAG.")

    es, ef = {}, {}
    wave = {}
    for tid in topo:
        deps = by_id[tid].get("deps", [])
        es[tid] = max((ef[d] for d in deps), default=0.0)
        ef[tid] = es[tid] + float(by_id[tid].get("duration", 1.0))
        wave[tid] = max((wave[d] + 1 for d in deps), default=0)

    makespan = max(ef.values(), default=0.0)
    ls, lf = {}, {}
    for tid in reversed(topo):
        children = adj[tid]
        lf[tid] = min((ls[c] for c in children), default=makespan)
        ls[tid] = lf[tid] - float(by_id[tid].get("duration", 1.0))

    schedule = []
    critical_path = []
    waves: Dict[int, List[str]] = {}
    for tid in topo:
        slack = round(ls[tid] - es[tid], 6)
        is_crit = abs(slack) < 1e-6
        if is_crit:
            critical_path.append(tid)
        waves.setdefault(wave[tid], []).append(tid)
        schedule.append({
            "id": tid, "duration": float(by_id[tid].get("duration", 1.0)),
            "es": es[tid], "ef": ef[tid], "ls": ls[tid], "lf": lf[tid],
            "slack": slack, "critical": is_crit, "wave": wave[tid],
        })
    return {
        "makespan": makespan,
        "critical_path": critical_path,
        "waves": [waves[k] for k in sorted(waves)],
        "schedule": schedule,
    }

def to_mermaid(tasks: List[dict], plan: dict) -> str:
    crit = set(plan["critical_path"])
    lines = ["flowchart LR"]
    for t in tasks:
        tid = t["id"]
        lines.append(f'    {tid}["{tid} ({t.get("duration", 1)}h)"]')
        if tid in crit:
            lines.append(f"    style {tid} stroke:#fb7185,stroke-width:2.5px")
    for t in tasks:
        for d in t.get("deps", []):
            lines.append(f"    {d} --> {t['id']}")
    return "\n".join(lines)
