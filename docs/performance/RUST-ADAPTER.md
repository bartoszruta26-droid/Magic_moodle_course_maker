# MM-0.2.3-1.2 — process boundary measurement

The explicit Rust adapter and Python reference share a versioned UTF-8/LF scan contract.
The benchmark includes executable startup and copying stdin/stdout, alternating
30 paired samples at 1 B, 1 KiB, 1 MiB and 8 MiB after a separate first call
and three warmups. Each sample is compared with the reference result.
The report records SHA, binary digest, raw samples, median and p95.
No shared-process RSS comparison or full GIFT/MBZ pipeline claim is made.
No native production activation. A forced Rust backend fails explicitly;
auto uses Python. The executable is operator-provided and must be trusted.
A prior cross-language process experiment favored Python; these measurements
test the adapter boundary and do not replace the full-pipeline acceptance gate.
