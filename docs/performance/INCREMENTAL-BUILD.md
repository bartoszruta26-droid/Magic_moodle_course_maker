# MM-0.2.2-2.2 — incremental builder measurements

Run `python -m magic_moodle.build_comparison --output build/performance/incremental-build.json`
on a checkout with make and the existing C/C++ toolchain. A temporary copy
is built clean, unchanged, with a single C++ source probe and a shared-header
probe. The report contains observed wall time and SHA-256/mtime of all
three existing launcher binaries. Unchanged compilation and unexpected
rebuilds fail the measurement.

This measures existing compatibility launchers only, not a Rust/C++ native
course engine or production runtime. A single CI observation is not a
statistical baseline. Dependency caches, broader Python test selection,
compiler-flag invalidation and a full pipeline comparison remain separate
work. The required complete Core tests workflow is unchanged.
