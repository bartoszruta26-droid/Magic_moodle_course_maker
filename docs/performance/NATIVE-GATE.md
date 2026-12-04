# MM-0.2.2-1.3 — native performance qualification

`python -m magic_moodle.performance_gate policy.json report.json` evaluates
an explicit predeclared policy (schema_version=1, mode=native/asm,
workloads mapping stable IDs to pipeline/kernel/small). Exactly one full
pipeline and, for ASM, at least one kernel are mandatory. Pin the policy
SHA-256 before collecting comparable measurements.

Report fields: schema_version, policy_sha256, reference_sha, candidate_sha,
ci_ref, checks (differential, negative, regression, portability), results.
Each result must report semantic_match, same_environment, same_input,
cold_warm_recorded, warmups, paired_repetitions, reference and candidate
metrics (median_ns, p95_ns, peak_rss_bytes). Absent observations remain
BLOCKED; measured regressions yield NO_GO. Native requires 1.20x pipeline
median improvement or 25% lower RSS with no >5% time/p95 regression. ASM
requires 1.15x kernel and 5% pipeline reduction. A GO_CANDIDATE is not
authorization and requires independent verification of CI and report bytes.

Existing isolated GIFT/YAML experiments do not constitute a complete
native/full-pipeline report. No native implementation is accepted here.

An optional `max_rss_ratio` is part of the predeclared policy and its digest.
If omitted, the previous architecture thresholds are unchanged. Identical
repository revisions may contain different implementations: require distinct
`reference_backend` and `candidate_backend` names when the SHAs are equal.
This supports same-checkout comparisons without treating repeated measurements
of the same implementation as native migration evidence.
