"""Summarize observed AutoPilot work windows; never perform repository writes."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
import math
import re
from pathlib import Path

STATES = {"READY", "ACTIVE", "VERIFY", "DONE", "BLOCKED"}
SHA = re.compile(r"[0-9a-f]{40}")


def _timestamp(value: str) -> datetime:
    if not isinstance(value, str):
        raise ValueError("An offset-aware ISO timestamp is required.")
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.utcoffset() is None:
        raise ValueError("An offset-aware ISO timestamp is required.")
    return result


def _nonnegative(value, *, integer=False):
    if value is None:
        return None
    if type(value) not in (int, float) or (integer and type(value) is not int):
        raise ValueError("Expected a nonnegative observed number or null.")
    if value < 0 or (type(value) is float and not math.isfinite(value)):
        raise ValueError("Expected a nonnegative finite observed number.")
    return value


def _task_id(value):
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError("Invalid task identity.")
    return value


def summarize_window(window: dict) -> dict:
    """Count final unique DONE transitions, excluding previously completed tasks.

    Evidence references are caller-observed inputs, not independently fetched
    here. Missing telemetry is null, never silently replaced by zero.
    """
    if not isinstance(window, dict) or window.get("schema_version") != 1:
        raise ValueError("Unsupported telemetry schema.")
    start, end = _timestamp(window["started_at"]), _timestamp(window["ended_at"])
    seconds = (end - start).total_seconds()
    if seconds < 0:
        raise ValueError("Window end precedes start.")
    baseline = window["baseline_done"]
    events = window["events"]
    if not isinstance(baseline, list) or not isinstance(events, list):
        raise ValueError("Expected baseline and event arrays.")
    already_done = {_task_id(value) for value in baseline}
    if len(already_done) != len(baseline):
        raise ValueError("Duplicate baseline task identity.")
    final = {}
    previous_time = start
    for event in events:
        if not isinstance(event, dict):
            raise ValueError("Invalid telemetry event.")
        when = _timestamp(event["observed_at"])
        if not previous_time <= when <= end:
            raise ValueError("Events must be chronological and within the window.")
        previous_time = when
        task = _task_id(event["task_id"])
        status = event["status"]
        if not isinstance(status, str) or status not in STATES:
            raise ValueError("Unknown task state.")
        if status == "DONE":
            commit = event.get("commit_sha")
            receipt = event.get("verification_ref")
            if not isinstance(commit, str) or SHA.fullmatch(commit) is None:
                raise ValueError("DONE needs a full commit SHA.")
            if not isinstance(receipt, str) or not receipt.strip():
                raise ValueError("DONE needs a verification reference.")
        final[task] = status
    new_done = sorted(task for task, status in final.items()
                      if status == "DONE" and task not in already_done)
    verify = sorted(task for task, status in final.items() if status == "VERIFY")
    commits = window.get("verified_commits")
    if commits is not None:
        if not isinstance(commits, list) or any(
            not isinstance(c, str) or SHA.fullmatch(c) is None for c in commits
        ):
            raise ValueError("Expected full verified commit SHAs.")
        commits = len(set(commits))
    cost = _nonnegative(window.get("cost"))
    currency = window.get("currency")
    if cost is not None and (not isinstance(currency, str) or not re.fullmatch(r"[A-Z]{3}", currency)):
        raise ValueError("Observed cost needs a three-letter currency.")
    return {
        "schema_version": 1,
        "started_at": window["started_at"],
        "ended_at": window["ended_at"],
        "elapsed_seconds": seconds,
        "new_done": new_done,
        "done_count": len(new_done),
        "verify": verify,
        "verify_count": len(verify),
        "verified_tasks_per_hour": 3600 * len(new_done) / seconds if seconds else None,
        "verified_commit_count": commits,
        "ci_seconds": _nonnegative(window.get("ci_seconds")),
        "tool_calls": _nonnegative(window.get("tool_calls"), integer=True),
        "cost": cost,
        "currency": currency if cost is not None else None,
        "evidence_validation": "caller_supplied_not_independently_fetched",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("window", type=Path)
    args = parser.parse_args()
    with args.window.open(encoding="utf-8") as stream:
        window = json.load(stream)
    print(json.dumps(summarize_window(window), ensure_ascii=False, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
