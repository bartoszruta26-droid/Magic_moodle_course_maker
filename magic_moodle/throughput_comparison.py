"""Compare comparable, observed work windows without inventing telemetry."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import math
import statistics

from .throughput import _timestamp, summarize_window


def compare_windows(windows):
    if not isinstance(windows, list) or len(windows) < 3:
        raise ValueError("At least three observed windows are required.")
    reference = None
    summaries, counted = [], set()
    end = None
    prior_baseline = set()
    for window in windows:
        if not isinstance(window, dict):
            raise ValueError("Expected a window object.")
        # Explicit comparability metadata; equality is necessary, not a proof
        # of equal difficulty. The operator must independently verify it.
        profile = window.get("comparison_profile")
        fields = ("scope", "complexity", "gates", "environment")
        if not isinstance(profile, dict) or set(profile) != set(fields) or any(
            not isinstance(profile[key], str) or not profile[key].strip() for key in fields
        ):
            raise ValueError("Explicit comparison profile required.")
        if reference is None:
            reference = profile
        elif profile != reference:
            raise ValueError("Windows have different comparison profiles.")
        if window.get("measurement_kind") != "observed":
            raise ValueError("Synthetic or unknown measurements are not observations.")
        summary = summarize_window(window)
        start = _timestamp(window["started_at"])
        current_end = _timestamp(window["ended_at"])
        if end is not None and start < end:
            raise ValueError("Windows must be chronological and non-overlapping.")
        end = current_end
        if not summary["elapsed_seconds"]:
            raise ValueError("A comparable window must have positive elapsed time.")
        baseline = set(window["baseline_done"])
        if not prior_baseline.issubset(baseline) or not counted.issubset(baseline):
            raise ValueError("Baseline must retain previously verified tasks.")
        prior_baseline = baseline
        if counted.intersection(summary["new_done"]):
            raise ValueError("A verified task cannot be counted in multiple windows.")
        counted.update(summary["new_done"])
        summaries.append(summary)
    rates = [item["verified_tasks_per_hour"] for item in summaries]
    elapsed = sum(item["elapsed_seconds"] for item in summaries)
    durations = [item["elapsed_seconds"] for item in summaries]
    if max(durations) > min(durations) * 1.10:
        raise ValueError("Window durations differ by more than ten percent.")
    return {
        "window_count": len(summaries),
        "comparison_profile": reference,
        "windows": summaries,
        "unique_done": len(counted),
        "elapsed_seconds": elapsed,
        "weighted_tasks_per_hour": 3600 * len(counted) / elapsed,
        "median_tasks_per_hour": statistics.median(rates),
        "p95_tasks_per_hour": sorted(rates)[math.ceil(.95 * len(rates)) - 1],
        "p95_is_small_sample_estimate": len(rates) < 30,
        "evidence_validation": "caller_supplied_not_independently_fetched",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("windows", type=Path)
    args = parser.parse_args()
    data = json.loads(args.windows.read_text(encoding="utf-8"))
    print(json.dumps(compare_windows(data), ensure_ascii=False, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
