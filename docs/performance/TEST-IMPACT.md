# MM-0.2.2-2.2 — conservative early test selection

`python -m magic_moodle.incremental_checks --changed magic_moodle/gift.py --output build/performance/test-impact.json`
builds a static import graph of the Python packages and transitive dependents.
Changed test files are included directly. Unmapped/removed files, configuration,
unknown Git base, ambiguous analysis and no safe smaller subset fall back to
the entire suite. Dynamic-import modules are treated conservatively.

The Core workflow can run a smaller advisory suite first and record its observed
runtime and exit code. The required complete pytest suite remains unchanged.
The import graph is not proof of complete coverage; it cannot safely replace
full CI. The current dependency installation uses setup-python's existing pip
cache. Compiler-object cache measurements and full pipeline runtime comparison
remain separate. No claim of whole-session speedup is made.
