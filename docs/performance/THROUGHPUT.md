# MM-0.2.2-3.1 — throughput telemetry

Use `python -m magic_moodle.throughput /private/window.json` after recording an observed work window. This is a local aggregation tool, not a scheduler or automatic telemetry collector. It never writes to GitHub or Moodle. Keep operational data private.

Input schema version 1:
- started_at, ended_at: offset-aware ISO 8601 observations, same window.
- baseline_done: task IDs already verified before this window.
- events: chronological observations with task_id, status, observed_at; DONE additionally requires full commit_sha and verification_ref (e.g. independently checked CI receipt).
- optional verified_commits: full SHA array; ci_seconds, tool_calls, cost, currency: observed values or null. CI time is a separate metric, not added to wall time. Currency is required if cost is present.

The final observed task state determines the numerator; repeated commits/events and reopened tasks cannot inflate throughput. Zero elapsed time yields null rather than infinity. Missing optional observations remain null. The tool validates receipt shape, not authenticity: the operator must independently verify each receipt before supplying it. No measured production throughput is asserted by adding this tool or by its synthetic tests.

Compare only similar windows, task complexity, verification gates and execution environments. The roadmap's three comparable measured windows remain a separate task (MM-0.2.2-3.3).
