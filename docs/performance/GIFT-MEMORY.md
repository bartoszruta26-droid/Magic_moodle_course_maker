# MM-0.2.2-2.1 / 2.3 — isolated GIFT memory comparison

Run `python -m magic_moodle.gift_memory --output build/performance/gift-memory.json`.
Uses the same pinned reference as the paired timing comparison, the actual
candidate and identical UTF-8 fixtures (100, 1000, 10000 questions). Every
observation is a new process; five alternating repetitions per size.
Records peak RSS including imports, input and normalized result, before/after
high-water mark, parse/normalization wall time and equivalent semantic hashes.
This is not controlled cold-cache timing or production native backend evidence.
