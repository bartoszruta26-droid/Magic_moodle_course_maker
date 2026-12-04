from copy import deepcopy
from datetime import datetime, timedelta, timezone

import pytest

from magic_moodle.throughput_comparison import compare_windows


def windows():
    start = datetime(2026, 12, 4, tzinfo=timezone.utc)
    result = []
    baseline = []
    for i, count in enumerate([1, 2, 3]):
        at = start + timedelta(hours=i)
        tasks = [f"task-{i}-{j}" for j in range(count)]
        result.append({
            "schema_version": 1,
            "measurement_kind": "observed",
            "comparison_profile": {"scope": "test", "complexity": "same",
                                   "gates": "same", "environment": "same"},
            "started_at": at.isoformat(),
            "ended_at": (at + timedelta(hours=1)).isoformat(),
            "baseline_done": list(baseline),
            "events": [{"task_id": key, "status": "DONE", "observed_at": at.isoformat(),
                        "commit_sha": "a" * 40, "verification_ref": "test fixture"}
                       for key in tasks],
        })
        baseline.extend(tasks)
    return result


def test_comparison_uses_unique_verified_tasks():
    report = compare_windows(windows())
    assert report["unique_done"] == 6
    assert report["weighted_tasks_per_hour"] == 2
    assert report["median_tasks_per_hour"] == 2
    assert report["p95_is_small_sample_estimate"] is True


@pytest.mark.parametrize("problem", ["two", "synthetic", "profile", "overlap", "duplicate", "duration"])
def test_noncomparable_windows_are_rejected(problem):
    data = deepcopy(windows())
    if problem == "two":
        data.pop()
    elif problem == "synthetic":
        data[0]["measurement_kind"] = "synthetic"
    elif problem == "profile":
        data[1]["comparison_profile"]["gates"] = "different"
    elif problem == "overlap":
        data[1]["started_at"] = data[0]["started_at"]
    elif problem == "duplicate":
        data[1]["baseline_done"] = []
        data[1]["events"][0]["task_id"] = data[0]["events"][0]["task_id"]
    elif problem == "duration":
        data[2]["ended_at"] = "2026-12-04T04:00:00+00:00"
    with pytest.raises(ValueError):
        compare_windows(data)


def test_baseline_cannot_lose_previously_verified_tasks():
    data = windows()
    data[2]["baseline_done"] = []
    with pytest.raises(ValueError, match="Baseline must retain"):
        compare_windows(data)
