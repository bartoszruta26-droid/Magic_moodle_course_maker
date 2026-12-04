"""Compare the current GIFT parser with a pinned Python reference, offline."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import math
from pathlib import Path
import platform
import random
import statistics
import subprocess
import sys
import time
import types

from . import gift as candidate

REFERENCE_SHA = "fb0597d4770de9d777a2fb3197f3ac88d0bed434"


def load_reference(root: Path):
    # Only the pre-reviewed, immutable project source is executed; no user-supplied path/ref.
    code = subprocess.check_output(["git", "show", REFERENCE_SHA + ":magic_moodle/gift.py"], cwd=root)
    module = types.ModuleType("_mm_pinned_gift_reference")
    module.__file__ = f"{REFERENCE_SHA}:magic_moodle/gift.py"
    sys.modules[module.__name__] = module
    try:
        exec(compile(code, module.__file__, "exec"), module.__dict__)
    except BaseException:
        sys.modules.pop(module.__name__, None)
        raise
    return module


def outcome(parser, text):
    try:
        bank = parser.parse_gift(text)
        return {"bank": asdict(bank), "errors": parser.validate_question_bank(bank)}
    except parser.GiftParseError as exc:
        return {"error": str(exc)}


def fixtures():
    values = [
        "", "   ", "no header", "::bad:: Question {=A", "::q:: Żółć {=Tak ~Nie}",
        "::q:: Multiple {~%50% A ~%50% B ~%0% C}",
        "::q:: Number {=12..20}", "::q:: Number {#12.5:0.25#Good}",
        "::q:: Pair {=A -> B =C -> D}", "::q:: Essay {#MANUAL}",
        "::q:: True {TRUE#OK}", "::q:: Text {=a ~b} continued",
        "::q:: Escape \\{ here {=yes ~no}", "::q:: Bad {#12oops}",
    ]
    rng = random.Random(20261204)
    for _ in range(250):
        parts = []
        for i in range(rng.randrange(1, 8)):
            body = rng.choice(["{=Tak ~Nie}", "{~%50% A ~%50% B}", "{TRUE}", "{#2:0.1}", "{=unclosed", "{}"])
            parts.append(rng.choice(["", " ", "\t", "\n\n"]) + f"::q{i}:: Żółć " + body)
        values.append(rng.choice(["\n", "\r\n"]).join(parts))
    return values


def compare_semantics(reference, current, cases):
    count = 0
    for index, text in enumerate(cases):
        if outcome(reference, text) != outcome(current, text):
            raise ValueError(f"GIFT semantic mismatch in case {index}")
        count += 1
    return count


def _stats(samples):
    return {"median_ns": statistics.median(samples),
            "p95_ns": sorted(samples)[math.ceil(.95 * len(samples)) - 1],
            "samples_ns": samples}


def paired_measure(reference, current, size, repetitions=30, warmups=3):
    if type(size) is not int or not 1 <= size <= 10000 or type(repetitions) is not int or not 30 <= repetitions <= 100:
        raise ValueError("Invalid paired sample configuration.")
    text = "\n\n".join(f"::Q{i}:: Pytanie {i} — żółć {{~%50% A ~%50% B ~ C}}" for i in range(size))
    expected = outcome(reference, text)
    if expected != outcome(current, text) or len(expected.get("bank", {}).get("questions", [])) != size or expected["errors"]:
        raise ValueError("Benchmark input is not semantically equivalent.")
    samples = [[], []]
    for i in range(warmups + repetitions):
        for index in ([0, 1] if i % 2 == 0 else [1, 0]):
            parser = (reference, current)[index]
            start = time.perf_counter_ns()
            bank = parser.parse_gift(text)
            errors = parser.validate_question_bank(bank)
            elapsed = time.perf_counter_ns() - start
            if {"bank": asdict(bank), "errors": errors} != expected:
                raise ValueError("Timed result differs from the reference.")
            if i >= warmups:
                samples[index].append(elapsed)
    old, new = map(_stats, samples)
    speedup = old["median_ns"] / new["median_ns"]
    p95_ratio = new["p95_ns"] / old["p95_ns"]
    return {"size": size, "input_bytes": len(text.encode("utf-8")), "warmups": warmups,
            "paired_repetitions": repetitions, "reference": old, "candidate": new,
            "median_speedup": speedup, "candidate_p95_ratio": p95_ratio,
            "result_sha256": hashlib.sha256(json.dumps(expected, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
            "time_threshold_met": speedup >= 1.20 and p95_ratio <= 1.05}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    reference = load_reference(root)
    cases = fixtures()
    bank_files = sorted((root / "courses/03-kurs-masazysta-med10").glob("sections/**/questions.gift"))
    cases.extend(path.read_text(encoding="utf-8") for path in bank_files)
    count = compare_semantics(reference, candidate, cases)
    reports = [paired_measure(reference, candidate, size) for size in (100, 1000, 10000)]
    result = {"reference_sha": REFERENCE_SHA,
              "candidate_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
              "python": platform.python_version(), "platform": platform.platform(),
              "semantic_cases_passed": count, "repository_gift_files": len(bank_files),
              "reports": reports, "threshold": {"median_speedup_min": 1.20, "p95_ratio_max": 1.05},
              "decision": "measurement_only_no_native_or_release_authorization",
              "rss_comparison": None, "cache_controlled_cold": False}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"semantic_cases_passed": count, "reports": [{k: r[k] for k in ("size", "median_speedup", "candidate_p95_ratio", "time_threshold_met")} for r in reports]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
