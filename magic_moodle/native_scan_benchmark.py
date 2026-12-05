"""Measure the experimental Rust process boundary against Python, not full GIFT."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import statistics
import subprocess
import time
import math

from .native_scan import scan, MAX_BYTES
from .native_scan_ffi import RustFFIScan


def stats(samples):
    if not samples or any(type(n) is not int or n <= 0 for n in samples):
        raise ValueError("Invalid observations.")
    return {"median_ns": statistics.median(samples),
            "p95_ns": sorted(samples)[math.ceil(.95 * len(samples)) - 1],
            "samples_ns": samples}


def fixture(size):
    if type(size) is not int or not 1 <= size <= MAX_BYTES:
        raise ValueError("Invalid fixture size.")
    pattern = "::Żółć:: pytanie {=A ~B}\n".encode()
    n, remainder = divmod(size, len(pattern))
    return pattern * n + b"x" * remainder


def measure(binary, size, repetitions=30, *, ffi=None):
    if type(repetitions) is not int or not 1 <= repetitions <= 100:
        raise ValueError("Invalid repetition count.")
    data = fixture(size)
    expected = scan(data)
    samples = {"python": [], "rust_cli": []}
    if ffi is not None:
        samples["rust_ffi"] = []
    first = {}
    for i in range(repetitions + 4):
        keys = list(samples)
        offset = i % len(keys)
        order = keys[offset:] + keys[:offset]
        for name in order:
            start = time.perf_counter_ns()
            if name == "python":
                value = scan(data)
            elif name == "rust_cli":
                value = scan(data, backend="rust", executable=binary)
            else:
                value = ffi(data)
            elapsed = time.perf_counter_ns() - start
            if value != expected:
                raise ValueError("Scan semantic mismatch.")
            if i == 0:
                first[name] = elapsed
            elif i >= 4:
                samples[name].append(elapsed)
    report = {name: stats(values) for name, values in samples.items()}
    return {"bytes": size, "input_sha256": hashlib.sha256(data).hexdigest(),
            "semantic_match": True, "warmups": 3, "paired_repetitions": repetitions,
            "p95_small_sample": repetitions < 30, "first_calls_ns": first,
            "variants": report, "median_speedup": report["python"]["median_ns"] / report["rust_cli"]["median_ns"],
            "p95_ratio": report["rust_cli"]["p95_ns"] / report["python"]["p95_ns"],
            "ffi_median_speedup": (report["python"]["median_ns"] / report["rust_ffi"]["median_ns"] if ffi is not None else None),
            "ffi_p95_ratio": (report["rust_ffi"]["p95_ns"] / report["python"]["p95_ns"] if ffi is not None else None),
            "scope": "UTF8_and_LF_scan_CLI_includes_startup_FFI_excludes_library_load" if ffi is not None else "UTF8_and_LF_scan_including_process_startup",
            "rss_comparison": None, "cache": "first_call_not_controlled_cold"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", required=True, type=Path)
    parser.add_argument("--library", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    binary = args.binary.resolve(strict=True)
    source_sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    library = args.library.resolve(strict=True) if args.library else None
    ffi = RustFFIScan(library) if library else None
    rows = [measure(binary, size, ffi=ffi) for size in (1, 1024, 1024**2, 8 * 1024**2)]
    report = {"source_sha": source_sha, "binary_sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
              "library_sha256": hashlib.sha256(library.read_bytes()).hexdigest() if library else None,
              "python": platform.python_version(), "platform": platform.platform(),
              "rows": rows, "decision": "measurement_only_no_native_activation"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps([{key: row[key] for key in ("bytes", "median_speedup", "p95_ratio", "ffi_median_speedup", "ffi_p95_ratio")} for row in rows]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
