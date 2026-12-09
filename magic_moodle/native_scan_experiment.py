"""Experimental scan-v1 process adapter and differential benchmark."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import random
import statistics
import subprocess
import time

from .native_evidence_io import binary_digest, publish_report
from .native_process import run_bounded

MAX_BYTES = 16 * 1024 * 1024


def python_scan(data):
    if len(data) > MAX_BYTES:
        return ("too_large", None)
    try:
        data.decode("utf-8", errors="strict")
    except UnicodeError:
        return ("invalid_utf8", None)
    return ("ok", {"abi": 1, "bytes": len(data), "newlines": data.count(b"\n")})


def native_scan(executable, data, *, asm=False):
    executable = Path(executable).resolve(strict=True)
    if not executable.is_file():
        raise ValueError("Native executable must be a regular file.")
    run = run_bounded([str(executable), "--scan-v1-asm" if asm else "--scan-v1"],
                      input=data, timeout=30, limit=1024)
    if run.returncode in (4, 5):
        expected = b"too_large" if run.returncode == 4 else b"invalid_utf8"
        if run.stderr.strip() != expected or run.stdout.strip():
            raise ValueError("Malformed native error receipt.")
        return (expected.decode(), None)
    if run.returncode != 0:
        raise RuntimeError("Native scan failed with status " + str(run.returncode))
    if len(run.stdout) > 1024 or run.stderr.strip():
        raise ValueError("Malformed native success receipt.")
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate native response key.")
            result[key] = value
        return result
    result = json.loads(run.stdout, object_pairs_hook=unique_object)
    if not isinstance(result, dict) or set(result) != {"abi", "bytes", "newlines"} or any(
        type(result[k]) is not int for k in result
    ) or result["abi"] != 1 or result["bytes"] != len(data) or not 0 <= result["newlines"] <= len(data):
        raise ValueError("Native scan violated the ABI.")
    return ("ok", result)


def rust_ffi_runner(scan):
    from .native_scan import ScanError
    def run(data):
        try:
            return ("ok", scan(data))
        except ScanError as exc:
            if str(exc) not in ("too_large", "invalid_utf8"):
                raise
            return (str(exc), None)
    return run


def fixtures():
    rng = random.Random(20261204)
    result = [b"", b"\n", b"\r\n", "Żółć😀\n".encode(), b"\xff", b"\xc0\x80",
              b"\xed\xa0\x80", b"\xf4\x90\x80\x80", b"\xe2\x82", b"\0",
              b"a" * (MAX_BYTES + 1)]
    alphabet = ["a", "ż", "ę", "😀", "\n", "\r", "\t", "\0"]
    for _ in range(60):
        result.append("".join(rng.choice(alphabet) for _ in range(rng.randrange(100))).encode())
        result.append(bytes(rng.randrange(256) for _ in range(rng.randrange(100))))
    return result


def compare(runners):
    cases = fixtures()
    for i, data in enumerate(cases):
        expected = python_scan(data)
        for key, runner in runners.items():
            if runner(data) != expected:
                raise ValueError(f"{key} semantic mismatch in case {i}")
    return len(cases)


def stats(samples):
    return {"median_ns": statistics.median(samples),
            "p95_ns": sorted(samples)[math.ceil(.95 * len(samples)) - 1],
            "samples_ns": samples}


def measure(runners, size, repetitions=30):
    if type(size) is not int or not 1 <= size <= MAX_BYTES or type(repetitions) is not int or not 30 <= repetitions <= 100:
        raise ValueError("Invalid benchmark size or repetition count.")
    line = "Pytanie Żółć {=A ~B}\n".encode()
    data = line * (size // len(line)) + b"a" * (size % len(line))
    expected = python_scan(data)
    if "python" in runners:
        raise ValueError("Reference backend cannot be overridden.")
    all_runners = {"python": python_scan, **runners}
    keys = list(all_runners)
    samples = {key: [] for key in keys}
    for i in range(repetitions + 3):
        offset = i % len(keys)
        for key in keys[offset:] + keys[:offset]:
            start = time.perf_counter_ns()
            result = all_runners[key](data)
            duration = time.perf_counter_ns() - start
            if result != expected:
                raise ValueError("Timed scan semantic mismatch.")
            if i >= 3:
                samples[key].append(duration)
    return {"input_bytes": len(data), "input_sha256": hashlib.sha256(data).hexdigest(),
            "warmups": 3, "paired_repetitions": repetitions,
            "result": expected[1], "timings": {key: stats(values) for key, values in samples.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rust", type=Path, required=True)
    parser.add_argument("--cpp", type=Path, required=True)
    parser.add_argument("--cpp-library", type=Path)
    parser.add_argument("--rust-library", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    runners = {"rust": lambda d: native_scan(args.rust, d),
               "cpp": lambda d: native_scan(args.cpp, d),
               "cpp_asm": lambda d: native_scan(args.cpp, d, asm=True)}
    library = args.cpp_library.resolve(strict=True) if args.cpp_library else None
    if library is not None:
        from .native_cpp_ffi import CppFFIScan
        runners.update(cpp_ffi=CppFFIScan(library), asm_ffi=CppFFIScan(library, asm=True))
    rust_library = args.rust_library.resolve(strict=True) if args.rust_library else None
    if rust_library is not None:
        from .native_scan_ffi import RustFFIScan
        runners["rust_ffi"] = rust_ffi_runner(RustFFIScan(rust_library))
    artifacts = {"rust": args.rust, "cpp": args.cpp}
    if library is not None:
        artifacts["cpp_library"] = library
    if rust_library is not None:
        artifacts["rust_library"] = rust_library
    before = {name: binary_digest(path) for name, path in artifacts.items()}
    count = compare(runners)
    result = {"source_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "python": platform.python_version(), "platform": platform.platform(),
              "semantic_cases_passed": count, "reports": [measure(runners, size) for size in (1024, 1048576, 8388608)],
              "binary_sha256": before,
              "cpp_library_sha256": before.get("cpp_library"),
              "rust_library_sha256": before.get("rust_library"),
              "scope": "UTF8_and_LF_scan_CLI_includes_startup_FFI_excludes_library_load" if library or rust_library else "UTF8_and_byte_count_only_including_subprocess_overhead",
              "cli_transport": "bounded_posix_capture_with_temporary_input_file" if os.name == "posix" else "legacy_capture_postread_limit",
              "decision": "measurement_only_no_native_backend_activation"}
    if before != {name: binary_digest(path) for name, path in artifacts.items()}:
        raise ValueError("Native artifact changed during measurement.")
    publish_report(args.output, result)
    print(json.dumps({"semantic_cases_passed": count, "reports": [
        {"input_bytes": row["input_bytes"], "medians_ns": {key: value["median_ns"] for key, value in row["timings"].items()}}
        for row in result["reports"]]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
