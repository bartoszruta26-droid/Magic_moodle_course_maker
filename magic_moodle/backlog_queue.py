"""Read-only selection of AutoPilot roadmap work, not an execution checkpoint."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

STATES = {"READY", "ACTIVE", "VERIFY", "DONE", "BLOCKED"}
SHA = re.compile(r"[a-f0-9]{40}")


def load_graph(backlog: dict) -> tuple[dict, list[str]]:
    if not isinstance(backlog, dict) or type(backlog.get("schema_version")) is not int or backlog.get("schema_version") != 2:
        raise ValueError("Unsupported backlog schema.")
    tasks, versions = {}, []
    work_ids = set()
    for version in backlog["versions"]:
        v = version["version"]
        if not isinstance(v, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", v) or v in versions:
            raise ValueError("Invalid or repeated milestone.")
        versions.append(v)
        for work in version["works"]:
            work_id = work["id"]
            if not isinstance(work_id, str) or not work_id.startswith("MM-" + v + "-") or work_id in work_ids:
                raise ValueError("Invalid or repeated work ID.")
            work_ids.add(work_id)
            for task in work["tasks"]:
                key = task["id"]
                if not isinstance(key, str) or key in tasks or not key.startswith(work["id"] + ".") or not work["id"].startswith("MM-" + v + "-"):
                    raise ValueError("Invalid or repeated task ID.")
                deps = task["depends_on"]
                if not isinstance(deps, list) or any(not isinstance(d, str) for d in deps) or len(deps) != len(set(deps)):
                    raise ValueError("Invalid or repeated prerequisite.")
                if task["priority"] not in {"P0", "P1", "P2"} or task["initial_state"] != ("BLOCKED" if deps else "READY"):
                    raise ValueError("Invalid priority or initial state.")
                tasks[key] = {**task, "version": v}
    if not tasks:
        raise ValueError("Empty backlog.")
    for key, task in tasks.items():
        if any(dep not in tasks or dep == key for dep in task["depends_on"]):
            raise ValueError(f"Unknown or self prerequisite: {key}")
    # Kahn traversal: visit each dependency edge once, including deep chains.
    indegree = {key: len(task["depends_on"]) for key, task in tasks.items()}
    successors = {key: [] for key in tasks}
    for key, task in tasks.items():
        for dep in task["depends_on"]:
            successors[dep].append(key)
    ready = [key for key, degree in indegree.items() if degree == 0]
    visited = 0
    while ready:
        key = ready.pop()
        visited += 1
        for successor in successors[key]:
            indegree[successor] -= 1
            if indegree[successor] == 0:
                ready.append(successor)
    if visited != len(tasks):
        raise ValueError("Cyclic task dependencies.")
    return tasks, versions


def select_ready(backlog: dict, observations: dict, *, versions: list[str], limit: int = 27,
                 cleared_external_gates: list[str] | None = None) -> dict:
    tasks, order = load_graph(backlog)
    if not isinstance(versions, list) or not versions or any(v not in order for v in versions) or len(set(versions)) != len(versions):
        raise ValueError("Explicit milestone scope required.")
    if type(limit) is not int or limit < 1:
        raise ValueError("Positive candidate limit required.")
    if not isinstance(observations, dict) or set(observations) - set(tasks):
        raise ValueError("Unknown observation task.")
    gates = cleared_external_gates if cleared_external_gates is not None else []
    if not isinstance(gates, list) or any(g not in tasks or not tasks[g].get("external_gate") for g in gates):
        raise ValueError("Unknown external gate.")
    states = {}
    for key, record in observations.items():
        if not isinstance(record, dict) or record.get("state") not in STATES:
            raise ValueError("Invalid observed task state.")
        state = record["state"]
        if state == "DONE":
            commit = record.get("commit_sha")
            receipt = record.get("verification_ref")
            if not isinstance(commit, str) or SHA.fullmatch(commit) is None or not isinstance(receipt, str) or not receipt.strip():
                raise ValueError("DONE needs caller-verified commit and receipt.")
        states[key] = state
    done = {key for key, state in states.items() if state == "DONE"}
    for key, state in states.items():
        if state == "ACTIVE" and tasks[key].get("external_gate") and key not in gates:
            raise ValueError(f"Uncleared external gate of {key}.")
        if state in {"DONE", "ACTIVE", "VERIFY"} and not set(tasks[key]["depends_on"]) <= done:
            raise ValueError(f"Unverified dependency of {key}.")
    active = sorted(key for key, state in states.items() if state == "ACTIVE")
    if len(active) > 1:
        raise ValueError("At most one ACTIVE task is allowed.")
    scoped = {key for key, task in tasks.items() if task["version"] in versions}
    candidates, blocked = [], {}
    for key in sorted(scoped):
        state = states.get(key)
        if state in {"DONE", "ACTIVE", "VERIFY"}:
            continue
        reasons = []
        if state == "BLOCKED":
            reasons.append("explicit_runtime_block")
        reasons.extend("prerequisite:" + d for d in tasks[key]["depends_on"] if d not in done)
        if tasks[key].get("external_gate") and key not in gates:
            reasons.append("external_gate_not_cleared")
        if reasons:
            blocked[key] = reasons
        else:
            candidates.append(key)
    unlock_counts = {}
    for other in scoped - done:
        for dep in tasks[other]["depends_on"]:
            unlock_counts[dep] = unlock_counts.get(dep, 0) + 1
    version_rank = {version: i for i, version in enumerate(order)}
    def rank(key):
        return (tasks[key]["priority"], version_rank[tasks[key]["version"]],
                -unlock_counts.get(key, 0), key)
    candidates.sort(key=rank)
    return {"ready": candidates[:limit] if not active else [],
            "ready_count": len(candidates), "blocked": blocked, "active": active,
            "verify": sorted(key for key in scoped if states.get(key) == "VERIFY"),
            "done": sorted(scoped & done), "scope": versions,
            "authorization": "not_granted_by_this_report",
            "evidence_validation": "caller_supplied_not_independently_fetched"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("backlog", type=Path)
    parser.add_argument("observations", type=Path)
    parser.add_argument("--version", action="append", required=True)
    parser.add_argument("--limit", type=int, default=27)
    parser.add_argument("--cleared-gate", action="append", default=[])
    args = parser.parse_args()
    backlog = json.loads(args.backlog.read_text(encoding="utf-8"))
    observations = json.loads(args.observations.read_text(encoding="utf-8"))
    print(json.dumps(select_ready(backlog, observations, versions=args.version, limit=args.limit,
                                 cleared_external_gates=args.cleared_gate), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
