"""Full parser comparison using explicit native shared libraries (no production switch)."""
from __future__ import annotations
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import time

from . import gift
from .gift_comparison import fixtures
from .native_gift_benchmark import outcome, stats
from .native_gift_experiment import NativeLibrary


def run(libraries, root):
    variants = {"python": gift.parse_gift}
    handles = {key: NativeLibrary(path) for key, path in libraries.items()}
    variants.update({key: value.parse for key, value in handles.items()})
    cases = fixtures()
    paths = sorted((root / "courses/03-kurs-masazysta-med10").glob("sections/**/questions.gift"))
    cases.extend(p.read_text(encoding="utf-8") for p in paths)
    # Additional byte/Unicode edge cases, including empty and escaped fragments.
    cases.extend(["::q:: " + "ż" * n + " \\{ {=Tak ~Nie}" for n in range(65)])
    for index, source in enumerate(cases):
        expected = outcome(variants["python"], source)
        for key in libraries:
            if outcome(variants[key], source) != expected:
                raise ValueError(f"{key} semantic mismatch in case {index}")
    for handle in handles.values():
        c = handle._ctypes
        for frame in (b"BAD!\0\0\0\0", b"MMG1\1\0\0\0\1\0\0\0\xff",
                      b"MMG1\0\0\0\0extra", b"MMG1\1\0\0\0"):
            inp = c.create_string_buffer(frame, len(frame))
            out = c.create_string_buffer(b"X" * 16, 16)
            if handle._call(inp, len(frame), out, 16) != -2 or out.raw != b"X" * 16:
                raise ValueError("Malformed FFI frame modified output or was accepted.")
        frame = b"MMG1\1\0\0\0\2\0\0\0{}"
        inp = c.create_string_buffer(frame, len(frame))
        out = c.create_string_buffer(b"X" * 16, 16)
        if handle._call(inp, len(frame), out, 15) != -3 or out.raw != b"X" * 16:
            raise ValueError("Insufficient FFI output buffer accepted.")
    reports = []
    for size in (100, 1000, 10000):
        source = "\n\n".join(f"::Q{i}:: Pytanie {i} — żółć {{~%50% A ~%50% B ~ C}}" for i in range(size))
        expected = outcome(variants["python"], source)
        if expected["errors"]:
            raise ValueError("Invalid fixture.")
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
                    raise ValueError("Timed FFI result mismatch.")
                if i >= 3:
                    samples[key].append(elapsed)
        summary = {k: stats(v) for k, v in samples.items()}
        for key in libraries:
            s = summary[key]
            s["speedup"] = summary["python"]["median_ns"] / s["median_ns"]
            s["p95_ratio"] = s["p95_ns"] / summary["python"]["p95_ns"]
            s["time_threshold_met"] = s["speedup"] >= 1.20 and s["p95_ratio"] <= 1.05
        reports.append({"size": size, "input_bytes": len(source.encode()), "variants": summary})
    return {"source_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "python": platform.python_version(), "platform": platform.platform(),
            "semantic_cases_passed_per_native": len(cases), "warmups": 3, "repetitions": 30,
            "libraries": {k: {"bytes": v.stat().st_size, "sha256": hashlib.sha256(v.read_bytes()).hexdigest()} for k,v in libraries.items()},
            "reports": reports, "rss_comparison": None,
            "decision": "measurement_only_no_production_backend_activation"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("rust", "cpp", "sse2", "asm"):
        parser.add_argument("--" + name, type=Path, required=name in {"rust", "cpp"})
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    libraries = {key: getattr(args,key) for key in ("rust","cpp","sse2","asm") if getattr(args,key) is not None}
    result = run(libraries, Path.cwd())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"semantic_cases_passed_per_native": result["semantic_cases_passed_per_native"],
        "reports": [{"size": r["size"], "variants": {k: {n: v[n] for n in ("speedup","p95_ratio","time_threshold_met")}
                    for k,v in r["variants"].items() if k != "python"}} for r in result["reports"]]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
