from copy import deepcopy

import pytest

from magic_moodle.performance_gate import evaluate, policy_digest


def fixture(mode="native"):
    policy = {"schema_version": 1, "mode": mode,
              "workloads": {"course": "pipeline", "parser": "kernel", "small": "small"}}
    row = {"semantic_match": True, "warmups": 3, "paired_repetitions": 30,
           "same_environment": True, "same_input": True, "cold_warm_recorded": True,
           "reference": {"median_ns": 100, "p95_ns": 110, "peak_rss_bytes": 100},
           "candidate": {"median_ns": 80, "p95_ns": 90, "peak_rss_bytes": 100}}
    report = {"schema_version": 1, "policy_sha256": policy_digest(policy),
              "reference_sha": "a" * 40, "candidate_sha": "b" * 40,
              "ci_ref": "fixture",
              "checks": dict.fromkeys(("differential", "negative", "regression", "portability"), True),
              "results": {key: deepcopy(row) for key in policy["workloads"]}}
    return policy, report


def test_candidate_only_when_full_pipeline_passes():
    policy, report = fixture()
    result = evaluate(policy, report)
    assert result["decision"] == "GO_CANDIDATE" and result["authorization"] == "none"
    report["results"]["course"]["candidate"]["median_ns"] = 95
    report["results"]["course"]["candidate"]["p95_ns"] = 100
    assert evaluate(policy, report)["decision"] == "NO_GO"
    report["results"]["course"]["candidate"]["peak_rss_bytes"] = 75
    assert evaluate(policy, report)["decision"] == "GO_CANDIDATE"


@pytest.mark.parametrize("field", ["ci_ref", "candidate_sha", "results"])
def test_missing_evidence_cannot_pass(field):
    policy, report = fixture()
    del report[field]
    assert evaluate(policy, report)["decision"] == "BLOCKED"


def test_rejects_semantic_or_tail_regression():
    policy, report = fixture()
    report["results"]["small"]["semantic_match"] = False
    report["results"]["small"]["candidate"]["p95_ns"] = 120
    result = evaluate(policy, report)
    assert result["decision"] == "NO_GO"
    assert "small:semantic_mismatch" in result["failures"]
    assert "small:time_regression" in result["failures"]


def test_asm_requires_both_kernel_and_pipeline_gain():
    policy, report = fixture("asm")
    assert evaluate(policy, report)["decision"] == "GO_CANDIDATE"
    report["results"]["parser"]["candidate"]["median_ns"] = 89
    assert evaluate(policy, report)["decision"] == "NO_GO"


def test_changed_policy_is_rejected():
    policy, report = fixture()
    policy["workloads"]["new"] = "small"
    with pytest.raises(ValueError, match="policy differs"):
        evaluate(policy, report)


def test_speedup_does_not_hide_memory_regression():
    policy, report = fixture()
    policy["max_rss_ratio"] = 1.05
    report["policy_sha256"] = policy_digest(policy)
    report["results"]["course"]["candidate"]["peak_rss_bytes"] = 106
    result = evaluate(policy, report)
    assert result["decision"] == "NO_GO"
    assert "course:memory_regression" in result["failures"]


def test_same_revision_requires_distinct_backend_identity():
    policy, report = fixture()
    report["candidate_sha"] = report["reference_sha"]
    assert evaluate(policy, report)["decision"] == "BLOCKED"
    report.update(reference_backend="python", candidate_backend="rust")
    assert evaluate(policy, report)["decision"] == "GO_CANDIDATE"


def test_rejects_malformed_schema_and_checks():
    policy, report = fixture()
    report["checks"] = []
    with pytest.raises(ValueError, match="checks"):
        evaluate(policy, report)
    policy, report = fixture()
    report["schema_version"] = True
    with pytest.raises(ValueError, match="report"):
        evaluate(policy, report)


@pytest.mark.parametrize("value", [10 ** 400, float("inf"), float("nan"), 1e-200, True, 0])
def test_invalid_measurement_magnitude_cannot_pass(value):
    policy, report = fixture()
    report["results"]["course"]["candidate"]["median_ns"] = value
    assert evaluate(policy, report)["decision"] == "BLOCKED"


@pytest.mark.parametrize("mode", [[], {}, None])
def test_invalid_mode_type(mode):
    policy, report = fixture()
    policy["mode"] = mode
    with pytest.raises(ValueError, match="Explicit mode"):
        evaluate(policy, report)


def test_invalid_workload_kind_type():
    policy, report = fixture()
    policy["workloads"]["course"] = []
    with pytest.raises(ValueError, match="Invalid workload"):
        evaluate(policy, report)
