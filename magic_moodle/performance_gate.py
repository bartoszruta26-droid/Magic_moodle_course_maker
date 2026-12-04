"""Evaluate a predeclared performance policy against observed benchmark evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

SHA = re.compile(r"[0-9a-f]{40}")


def policy_digest(policy):
    return hashlib.sha256(json.dumps(policy, sort_keys=True, separators=(",", ":"),
                                     allow_nan=False).encode("utf-8")).hexdigest()


def positive(value):
    # Restrict observations to a finite, representable range so ratios
    # cannot overflow or underflow to invalid JSON numbers.
    return type(value) in (int, float) and 1e-100 <= value <= 1e100



def evaluate(policy, report):
    """Return a candidate decision, never permission to install or publish.

    Policy is chosen before the experiment. The caller must independently
    verify that the policy digest, benchmark data and CI references are real.
    Missing observations cannot pass the gate.
    """
    if not isinstance(policy, dict) or type(policy.get("schema_version")) is not int or policy["schema_version"] != 1:
        raise ValueError("Unsupported policy.")
    rss_limit = policy.get("max_rss_ratio")
    if rss_limit is not None and not positive(rss_limit):
        raise ValueError("Invalid memory regression budget.")
    mode = policy.get("mode")
    workloads = policy.get("workloads")
    if not isinstance(mode, str) or mode not in {"native", "asm"} or not isinstance(workloads, dict) or not workloads:
        raise ValueError("Explicit mode and workload policy required.")
    if any(not isinstance(key, str) or not key or not isinstance(kind, str) or kind not in {"pipeline", "kernel", "small"}
           for key, kind in workloads.items()):
        raise ValueError("Invalid workload policy.")
    if list(workloads.values()).count("pipeline") != 1:
        raise ValueError("Exactly one full pipeline is required.")
    if mode == "asm" and "kernel" not in workloads.values():
        raise ValueError("ASM needs a measured kernel.")
    if not isinstance(report, dict) or type(report.get("schema_version")) is not int or report["schema_version"] != 1:
        raise ValueError("Unsupported benchmark report.")
    if report.get("policy_sha256") != policy_digest(policy):
        raise ValueError("Benchmark policy differs from the predeclared policy.")

    missing, failures, metrics = [], [], {}
    for key in ("reference_sha", "candidate_sha"):
        value = report.get(key)
        if not isinstance(value, str) or SHA.fullmatch(value) is None:
            missing.append(key)
    if not isinstance(report.get("ci_ref"), str) or not report["ci_ref"].strip():
        missing.append("ci_ref")
    checks = report.get("checks", {})
    if not isinstance(checks, dict):
        raise ValueError("Invalid benchmark checks.")
    # Different implementations may coexist at a single repository revision.
    if report.get("reference_sha") == report.get("candidate_sha") and "reference_sha" not in missing:
        reference_backend, candidate_backend = report.get("reference_backend"), report.get("candidate_backend")
        if (not isinstance(reference_backend, str) or not reference_backend.strip() or
            not isinstance(candidate_backend, str) or not candidate_backend.strip() or
            reference_backend.strip().casefold() == candidate_backend.strip().casefold()):
            missing.append("distinct_backend_identity")
    for key in ("differential", "negative", "regression", "portability"):
        result = checks.get(key)
        if result is False:
            failures.append("check_failed:" + key)
        elif result is not True:
            missing.append("check:" + key)
    rows = report.get("results", {})
    if not isinstance(rows, dict) or set(rows) - set(workloads):
        raise ValueError("Unexpected workload results.")
    for key, kind in workloads.items():
        row = rows.get(key)
        if not isinstance(row, dict):
            missing.append(key)
            continue
        if row.get("semantic_match") is False:
            failures.append(key + ":semantic_mismatch")
        elif row.get("semantic_match") is not True:
            missing.append(key + ":semantic_match")
        if (type(row.get("warmups")) is not int or row["warmups"] < 3 or
            type(row.get("paired_repetitions")) is not int or row["paired_repetitions"] < 30):
            missing.append(key + ":sample_count")
        if row.get("same_environment") is not True or row.get("same_input") is not True:
            missing.append(key + ":comparability")
        if row.get("cold_warm_recorded") is not True:
            missing.append(key + ":cache_conditions")
        old, new = row.get("reference"), row.get("candidate")
        names = ("median_ns", "p95_ns", "peak_rss_bytes")
        if not all(isinstance(item, dict) and all(positive(item.get(n)) for n in names)
                   for item in (old, new)):
            missing.append(key + ":measurements")
            continue
        if old["p95_ns"] < old["median_ns"] or new["p95_ns"] < new["median_ns"]:
            raise ValueError("p95 cannot be less than the median.")
        speedup = old["median_ns"] / new["median_ns"]
        tail = new["p95_ns"] / old["p95_ns"]
        rss = new["peak_rss_bytes"] / old["peak_rss_bytes"]
        metrics[key] = {"median_speedup": speedup, "p95_ratio": tail, "rss_ratio": rss}
        if tail > 1.05 or speedup < 1 / 1.05:
            failures.append(key + ":time_regression")
        # Optional memory regression budget must be declared in the policy,
        # not retroactively introduced after measuring the candidate.
        if rss_limit is not None and rss > rss_limit:
            failures.append(key + ":memory_regression")
        if kind == "pipeline":
            if mode == "asm":
                if new["median_ns"] / old["median_ns"] > .95:
                    failures.append(key + ":asm_pipeline_threshold")
            elif not (speedup >= 1.20 or rss <= .75):
                failures.append(key + ":native_pipeline_threshold")
        elif mode == "asm" and kind == "kernel" and speedup < 1.15:
            failures.append(key + ":asm_kernel_threshold")

    decision = "NO_GO" if failures else "BLOCKED" if missing else "GO_CANDIDATE"
    return {"decision": decision, "failures": sorted(failures), "missing": sorted(missing),
            "metrics": metrics, "policy_sha256": policy_digest(policy),
            "authorization": "none", "evidence_validation": "caller_supplied_not_independently_fetched"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    result = evaluate(json.loads(args.policy.read_text(encoding="utf-8")),
                      json.loads(args.report.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
