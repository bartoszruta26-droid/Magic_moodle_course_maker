from copy import deepcopy

import pytest

from magic_moodle.throughput import summarize_window

SHA = "a" * 40


def event(task, status, at="2026-12-04T18:05:00Z"):
    result = {"task_id": task, "status": status, "observed_at": at}
    if status == "DONE":
        result.update(commit_sha=SHA, verification_ref="synthetic-test-receipt")
    return result


def window():
    return {"schema_version": 1, "started_at": "2026-12-04T18:00:00Z",
            "ended_at": "2026-12-04T18:30:00Z", "baseline_done": ["old"],
            "events": [event("old", "DONE"), event("new", "DONE"),
                       event("new", "DONE"), event("pending", "VERIFY")],
            "verified_commits": [SHA, SHA], "tool_calls": 5}


def test_unique_new_tasks_not_commits():
    result = summarize_window(window())
    assert result["done_count"] == 1
    assert result["verified_tasks_per_hour"] == 2
    assert result["verified_commit_count"] == 1
    assert result["verify"] == ["pending"]
    assert result["cost"] is None and result["ci_seconds"] is None
    assert result["tool_calls"] == 5


def test_reopened_task_not_counted():
    data = window()
    data["events"].append(event("new", "VERIFY"))
    assert summarize_window(data)["done_count"] == 0


def test_zero_duration_not_rate():
    data = window()
    data["ended_at"] = data["started_at"]
    data["events"] = []
    assert summarize_window(data)["verified_tasks_per_hour"] is None


@pytest.mark.parametrize("change", ["missing_evidence", "outside", "naive", "negative", "fractional_calls", "unknown", "cost_without_currency"])
def test_invalid_observations_rejected(change):
    data = deepcopy(window())
    if change == "missing_evidence":
        data["events"][0].pop("verification_ref")
    elif change == "outside":
        data["events"][0]["observed_at"] = "2026-12-04T17:59:00Z"
    elif change == "naive":
        data["started_at"] = "2026-12-04T18:00:00"
    elif change == "negative":
        data["ci_seconds"] = -1
    elif change == "fractional_calls":
        data["tool_calls"] = 1.5
    elif change == "unknown":
        data["events"][0]["status"] = "PASS"
    else:
        data["cost"] = 1
    with pytest.raises(ValueError):
        summarize_window(data)


@pytest.mark.parametrize("bad_status", [[], {}, None, True])
def test_invalid_state_type_is_rejected(bad_status):
    data = window()
    data["events"][0]["status"] = bad_status
    with pytest.raises(ValueError, match="Unknown task state"):
        summarize_window(data)


def test_duplicate_baseline_is_rejected():
    data = window()
    data["baseline_done"].append("old")
    with pytest.raises(ValueError, match="Duplicate baseline"):
        summarize_window(data)


def test_large_integer_tool_count_does_not_overflow_float_conversion():
    data = window()
    data["tool_calls"] = 10 ** 400
    assert summarize_window(data)["tool_calls"] == 10 ** 400
