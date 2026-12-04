"""Three-way comparison against the optimized Python full GIFT parser."""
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
import time

from . import gift
from .gift_comparison import fixtures
from .native_gift_experiment import parse_experimental, scan_native


def outcome(parse, source):
    try:
        bank = parse(source)
        return {"bank": asdict(bank), "errors": gift.validate_question_bank(bank)}
    except gift.GiftParseError as exc:
        return {"error": str(exc)}


def stats(samples):
    return {"median_ns": statistics.median(samples),
            "p95_ns": sorted(samples)[math.ceil(.95 * len(samples)) - 1],
            "samples_ns": samples}


def run(rust, cpp, root, sse2=None, asm=None):
    binaries = {"rust": rust, "cpp": cpp}
    if sse2 is not None:
        binaries["sse2"] = sse2
    if asm is not None:
        binaries["asm"] = asm
    variants = {"python": gift.parse_gift}
    variants.update({key: (lambda s, binary=binary: parse_experimental(s, binary))
                     for key, binary in binaries.items()})
    cases = fixtures()
    paths = sorted((root / "courses/03-kurs-masazysta-med10").glob("sections/**/questions.gift"))
    cases.extend(p.read_text(encoding="utf-8") for p in paths)
    rng = random.Random(20261204)
    alphabet = "abcż漢🙂{}\\ \n\t"
    fragments = ["".join(rng.choices(alphabet, k=rng.randrange(0, 100))) for _ in range(5000)]
    # Independently compare fragment boundaries without involving GIFT headers.
    def reference(fragment):
        depth, escaped, opening = 0, False, None
        for pos, char in enumerate(fragment):
            if escaped:
                escaped = False
                continue
            if char == "\\":
                escaped = True
            elif char == "{":
                if depth == 0:
                    opening = pos
                depth += 1
            elif char == "}" and depth:
                depth -= 1
                if depth == 0:
                    return opening, pos
        return None
    expected_offsets = list(map(reference, fragments))
    for binary in binaries.values():
        if scan_native(binary, fragments) != expected_offsets:
            raise ValueError("Native fragment mismatch.")
        # Malformed frames must fail atomically with no stdout.
        for frame in (b"", b"BAD!\0\0\0\0", b"MMG1\1\0\0\0\1\0\0\0\xff",
                      b"MMG1\0\0\0\0extra", b"MMG1\1\0\0\0"):
            result = subprocess.run([str(binary.resolve())], input=frame, capture_output=True, timeout=5)
            if result.returncode == 0 or result.stdout:
                raise ValueError("Native scanner accepted an invalid frame.")
    for i, source in enumerate(cases):
        expected = outcome(variants["python"], source)
        for key in binaries:
            if outcome(variants[key], source) != expected:
                raise ValueError(f"{key} full parser mismatch in case {i}")
    reports = []
    for size in (100, 1000, 10000):
        source = "\n\n".join(f"::Q{i}:: Pytanie {i} — żółć {{~%50% A ~%50% B ~ C}}" for i in range(size))
        expected = outcome(variants["python"], source)
        if expected["errors"] or len(expected["bank"]["questions"]) != size:
            raise ValueError("Invalid benchmark fixture.")
        samples = {key: [] for key in variants}
        for i in range(33):
            keys = list(variants)
            keys = keys[i % len(keys):] + keys[:i % len(keys)]
            for key in keys:
                start = time.perf_counter_ns()
                bank = variants[key](source)
                errors = gift.validate_question_bank(bank)
                elapsed = time.perf_counter_ns() - start
                if {"bank": asdict(bank), "errors": errors} != expected:
                    raise ValueError(f"Timed result mismatch: {key}")
                if i >= 3:
                    samples[key].append(elapsed)
        summary = {k: stats(v) for k, v in samples.items()}
        for key in binaries:
            s = summary[key]
            s["speedup"] = summary["python"]["median_ns"] / s["median_ns"]
            s["p95_ratio"] = s["p95_ns"] / summary["python"]["p95_ns"]
            s["time_threshold_met"] = s["speedup"] >= 1.20 and s["p95_ratio"] <= 1.05
        reports.append({"size": size, "input_bytes": len(source.encode()), "variants": summary})
    return {"source_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "python": platform.python_version(), "platform": platform.platform(),
            "semantic_cases_passed_per_native": len(cases), "fragment_cases_passed_per_native": len(fragments),
            "repository_gift_files": len(paths), "warmups": 3, "repetitions": 30,
            "binaries": {k: {"bytes": b.stat().st_size, "sha256": hashlib.sha256(b.read_bytes()).hexdigest()}
                         for k, b in binaries.items()},
            "reports": reports, "rss_comparison": None,
            "decision": "measurement_only_no_production_backend_activation"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rust", type=Path, required=True)
    parser.add_argument("--cpp", type=Path, required=True)
    parser.add_argument("--sse2", type=Path)
    parser.add_argument("--asm", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.rust, args.cpp, Path.cwd(), args.sse2, args.asm)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"semantic_cases_passed_per_native": result["semantic_cases_passed_per_native"],
                      "fragment_cases_passed_per_native": result["fragment_cases_passed_per_native"],
                      "reports": [{"size": r["size"], "variants": {k: {n: v[n] for n in ("speedup", "p95_ratio", "time_threshold_met")} for k, v in r["variants"].items() if k != "python"}} for r in result["reports"]]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
