# MM-0.2.2-3.3 — comparable observed windows

Run `python -m magic_moodle.throughput_comparison /private/windows.json`
on an array of at least three observed windows conforming to THROUGHPUT.md.
Each additionally requires measurement_kind=observed and comparison_profile
with explicit scope, complexity, gates and environment identifiers. Windows
must be chronological, non-overlapping, positive duration and within 10%
duration of one another. Duplicate new DONE task IDs are rejected.

The output includes weighted and median verified tasks/hour, nearest-rank
p95 (marked as a small-sample estimate below 30 windows) and the original
window summaries. The caller must independently verify all evidence and
comparability. No actual host throughput is established by synthetic unit
tests; real observed windows are still required before MM-0.2.2-3.3 can
be accepted. Keep operational data private.
