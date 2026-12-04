# MM-0.2.2-2.2 — compiler object cache experiment
This disposable fixture separates compile and link for the three existing
compatibility launchers; it does not modify the production Makefile.
A fresh cache, a clean rebuild using the same cache, and changed -O0 flags
are measured. Identical binaries and actual cache counters are required.
No cache is restored across users or jobs. Build duration is not runtime
or AI throughput. Results are one CI observation, not a statistical baseline.
Run python -m magic_moodle.compiler_cache --output build/performance/compiler-cache.json.
