# MM-0.2.3 — prototype scope and acceptance

The experimental workspace contains four independent operations:

- UTF-8 and LF scan (CLI ABI 1, bounded input).
- GIFT fragment balanced-answer-block locator (byte offsets, not full parser).
- Streaming manifest summary of already verified SHA-256/size records. Does
  not hash files, resolve paths or delete duplicates. Conflicting sizes and
  overflow are rejected; memory is bounded by the record limit.
- Conservative archive metadata-name preflight. Does not read ZIP/TAR/H5P
  containers or establish extraction safety. Link, type, compression and
  filesystem collision checks still belong to the archive reader.

All are candidates, not replacements of the Python/Moodle production path.
Observed paired draft workflow 47419265880 at 2b3f03c: median speedups
1.0021/1.0141/1.0047 at 10/100/250 questions, all below 1.20.
Observed Rust process workflow 47419759122 at 38b5a73: median speedups
0.001585/0.002752/0.613449/0.824723 at 1 B/1 KiB/1 MiB/8 MiB.
This favors Python for the measured process scan; it does not evaluate
a persistent process or in-process native ABI and is not a full native gate.
AArch64 runtime, complete GIFT semantics, real manifest and archive parity,
full pipeline comparison, RSS and native distribution acceptance remain open.
