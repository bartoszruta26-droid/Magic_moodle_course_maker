# Native GIFT — measured comparison and decision, 2026-12-04

Status: completed experiments, no production backend approval and no version publication.

## Evidence

- [Three-way subprocess experiment, run 47413221959](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47413221959), SHA 486a5930cc6facb45001013e55694ca2bed71ac1: success, 403 full-parser and 5,000 fragment cases per native implementation.
- [Five-way subprocess experiment, run 47413656445](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47413656445), SHA 48042a7c1375e2a63028b122d45106a3b16aa249: success, including C++ scalar, SSE2 and inline ASM, Rust, Python. All native variants passed 403 full-parser and 5,000 fragment cases. C++ sanitizer builds and self-tests passed.
- [Shared-library experiment, run 47414038936](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47414038936), SHA 6b0d124c11a2e59dc45a5fb37cf817b454133680: success, 468 full-parser cases per native variant, malformed frame and insufficient buffer rejection. All six triggered workflows passed.
- [Isolated kernel -O2/-O3, run 47414219474](https://github.com/bartoszruta26-droid/Magic_moodle_course_maker/actions/runs/47414219474), SHA a9e175a0b3cca8778268b5c3b7389d9a120d7d89: success. 30 repetitions per workload after 3 warmups. Logs and CI artifacts remain the primary numerical evidence.

## Full GIFT parse + validation, shared libraries

Relative speedup is Python median divided by candidate median; >1 is faster. p95 ratio is candidate divided by Python; <1 is better. The baseline is the already optimized Python parser, not the quadratic historical implementation.

| Items | Rust speedup / p95 | C++ speedup / p95 | SSE2 speedup / p95 | ASM speedup / p95 |
|---:|---:|---:|---:|---:|
| 100 | 1.06427 / 0.93017 | 1.06810 / 0.92821 | 1.06972 / 0.92670 | 1.06913 / 0.95579 |
| 1000 | 1.06247 / 0.93923 | 1.04581 / 0.95558 | 1.06028 / 0.93687 | 1.06796 / 0.95444 |
| 10000 | 1.05933 / 0.92923 | 1.05491 / 0.91632 | 1.06029 / 0.92379 | 1.05909 / 0.92329 |

No shared-library variant meets the predeclared 1.20x time threshold. Subprocess variants regress for small inputs and reach only ~1.057x at best for 10000 items in the five-way run. Direct C ABI mitigates process startup but copying, Unicode conversion, Python orchestration and full question parsing remain. RSS comparison of these variants is not yet available; therefore no claim regarding the alternative memory gate.

## ASM decision

Measured ASM / SSE2 speedup for the isolated first-special-byte kernel, at identical compiler optimization level: -O2 range 0.753589–0.849725; -O3 range 0.753443–0.890528. All 16 measured configurations are slower than compiler intrinsics, and none reaches 1.15x. The end-to-end ASM also does not achieve the required >=5% reduction relative to the best non-ASM native candidate. NO-GO for this assembly kernel. Preserve the experiment, do not enable it. This is not a judgment on other ASM kernels, hardware or media workloads.

## Next decision

Keep optimized Python as default GIFT parser. Retain the native implementations as experimental, with a preference to evaluate Rust/C++ for a larger cohesive stage rather than offloading one short scan. Reprofile actual complete pipeline and compare RSS. For a different native workload, define equal semantics, input limits and a measured hotspot before choosing Rust/C++/SIMD/ASM. No AArch64/NEON runtime evidence, no production Moodle deployment, no change to release numbers or existing schedules.
