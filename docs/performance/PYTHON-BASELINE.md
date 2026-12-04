# Python reference baseline (MM-0.2.2-1.1)

Five offline synthetic workloads exercise the actual Python GIFT parser and validation, Markdown renderer, YAML loader, native-backup metadata inspector and Course IR serialization. Run each in a fresh process, for example:

```sh
python -m magic_moodle.performance_baseline --workload gift --size 1000 --source-sha "$(git rev-parse HEAD)" --profile
```

The CI profile measures 100/1,000/10,000 logical items with one first call, three additional warmups and ten measured repetitions. It separates wall time and process CPU; process peak RSS includes fixture setup and interpreter lifetime. p95 below 30 samples is explicitly an estimate. Use --repetitions 30 or more for a stronger estimate. The first call is not a controlled cold filesystem cache; the archive fixture contains only metadata, not actual media payload. Profiling is a separate call, not included in timing. JSON records exact source SHA, environment, raw samples and result hash. No network or Moodle service is used by measured operations; dependency installation is outside the measurement.

Do not infer production bottlenecks from synthetic data alone. The fixture size for manifest is a number of activities, not bytes of input. The output hash is a repeatability check, not a proof of semantic equivalence with a future native backend. Paired cross-language harness, controlled cold cache, production-representative workload, I/O decomposition and GO/NO-GO thresholds remain later work.
