from copy import deepcopy
import json
from pathlib import Path

import pytest

from magic_moodle.backlog_queue import load_graph, select_ready

BACKLOG = Path(__file__).resolve().parents[2] / "docs" / "development-backlog.json"
V = ["0.2.1", "0.2.2", "0.2.3"]
A = "MM-0.2.2-3.1"
B = "MM-0.2.2-3.2"
G = "MM-0.2.1-1.2"


def backlog():
    return json.loads(BACKLOG.read_text(encoding="utf-8"))


def test_actual_roadmap_and_scope():
    data = backlog()
    tasks, versions = load_graph(data)
    assert len(tasks) == 135 and len(versions) == 15
    result = select_ready(data, {}, versions=V)
    assert A not in result["ready"]
    assert "external_gate_not_cleared" in result["blocked"][A]
    assert A in select_ready(data, {}, versions=V, cleared_external_gates=[A])["ready"]
    assert G not in result["ready"]
    assert B in result["blocked"]
    assert result["authorization"] == "not_granted_by_this_report"
    assert all(tasks[k]["version"] in V for k in result["ready"])


def test_dependency_unlock_and_external_gate():
    done = {A: {"state": "DONE", "commit_sha": "a" * 40, "verification_ref": "test-ci"}}
    result = select_ready(backlog(), done, versions=V, cleared_external_gates=[G])
    assert B in result["ready"] and G in result["ready"]
    assert A in result["done"]


def test_single_active_and_unresolved_verify():
    data = backlog()
    result = select_ready(data, {A: {"state": "ACTIVE"}}, versions=V, cleared_external_gates=[A])
    assert result["ready"] == [] and result["active"] == [A]
    result = select_ready(data, {A: {"state": "VERIFY"}}, versions=V)
    assert B in result["blocked"] and A in result["verify"]


def test_invalid_dependency_and_evidence():
    data = deepcopy(backlog())
    item = data["versions"][0]["works"][0]["tasks"][0]
    item["depends_on"] = ["MM-unknown"]
    item["initial_state"] = "BLOCKED"
    with pytest.raises(ValueError, match="Unknown"):
        load_graph(data)
    with pytest.raises(ValueError, match="DONE needs"):
        select_ready(backlog(), {A: {"state": "DONE"}}, versions=V)
    with pytest.raises(ValueError, match="Unverified dependency"):
        select_ready(backlog(), {B: {"state": "ACTIVE"}}, versions=V)


def test_cycle_is_rejected():
    data = backlog()
    tasks = data["versions"][0]["works"][0]["tasks"]
    tasks[0]["depends_on"] = [tasks[1]["id"]]
    tasks[1]["depends_on"] = [tasks[0]["id"]]
    tasks[0]["initial_state"] = tasks[1]["initial_state"] = "BLOCKED"
    with pytest.raises(ValueError, match="Cyclic"):
        load_graph(data)


def test_active_task_requires_explicit_external_gate():
    with pytest.raises(ValueError, match="Uncleared external gate"):
        select_ready(backlog(), {A: {"state": "ACTIVE"}}, versions=V)


def test_reject_float_schema_and_duplicate_work():
    from magic_moodle.backlog_queue import load_graph
    import pytest
    with pytest.raises(ValueError, match="schema"):
        load_graph({"schema_version": 2.0})
    work = {"id": "MM-0.2.1-1", "tasks": []}
    with pytest.raises(ValueError, match="repeated work ID"):
        load_graph({"schema_version": 2, "versions": [{"version": "0.2.1", "works": [work, work]}]})


def test_deep_dependency_chain_and_cycle():
    tasks = []
    for i in range(2500):
        deps = [f"MM-0.2.1-1.{i - 1}"] if i else []
        tasks.append({"id": f"MM-0.2.1-1.{i}", "depends_on": deps,
                      "priority": "P0", "initial_state": "BLOCKED" if deps else "READY"})
    data = {"schema_version": 2, "versions": [{"version": "0.2.1",
            "works": [{"id": "MM-0.2.1-1", "tasks": tasks}]}]}
    assert len(load_graph(data)[0]) == 2500
    assert select_ready(data, {}, versions=["0.2.1"])["ready"] == ["MM-0.2.1-1.0"]
    tasks[0]["depends_on"] = [tasks[-1]["id"]]
    tasks[0]["initial_state"] = "BLOCKED"
    with pytest.raises(ValueError, match="Cyclic"):
        load_graph(data)


def test_rank_prefers_more_direct_unlocks():
    data = {"schema_version": 2, "versions": [{"version": "0.2.1",
            "works": [{"id": "MM-0.2.1-1", "tasks": [
                {"id": "MM-0.2.1-1.1", "depends_on": [], "priority": "P0", "initial_state": "READY"},
                {"id": "MM-0.2.1-1.2", "depends_on": [], "priority": "P0", "initial_state": "READY"},
                {"id": "MM-0.2.1-1.3", "depends_on": ["MM-0.2.1-1.2"], "priority": "P0", "initial_state": "BLOCKED"}
            ]}]}]}
    assert select_ready(data, {}, versions=["0.2.1"])["ready"] == ["MM-0.2.1-1.2", "MM-0.2.1-1.1"]
