"""Independent consistency check for the seven-backend scan-only CI evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from .native_scan_experiment import fixtures, python_scan, stats
from .native_scan_rss import BACKENDS, fixture

SIZES = (1024, 1048576, 8388608)
CLI = {"rust", "cpp", "cpp_asm"}
ARTIFACT_KEYS = {"rust", "cpp", "rust_library", "cpp_library"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value, length):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{%d}" % length, value) is not None


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate evidence key.")
        result[key] = value
    return result


def read_report(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(1024 * 1024 + 1)
    require(len(raw) <= 1024 * 1024, "Evidence exceeds size limit.")
    def reject_constant(value):
        raise ValueError("Non-finite JSON constant.")
    return json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)


def validate(timing, rss, expected_sha):
    require(digest(expected_sha, 40), "Invalid expected source SHA.")
    require(isinstance(timing, dict) and isinstance(rss, dict), "Invalid evidence document.")
    require(timing.get("source_sha") == rss.get("source_sha") == expected_sha, "Source SHA mismatch.")
    require(timing.get("decision") == "measurement_only_no_native_backend_activation"
            and rss.get("authorization") == "none", "Unexpected authorization.")
    require(timing.get("scope") == "UTF8_and_LF_scan_CLI_includes_startup_FFI_excludes_library_load"
            and rss.get("scope") == "isolated_linux_worker_and_cli_child_peak_rss_not_simultaneous",
            "Measurement scope mismatch.")
    hashes = timing.get("binary_sha256")
    require(isinstance(hashes, dict) and set(hashes) == ARTIFACT_KEYS
            and all(digest(v, 64) for v in hashes.values()), "Invalid timing artifact hashes.")
    require(timing.get("rust_library_sha256") == hashes["rust_library"]
            and timing.get("cpp_library_sha256") == hashes["cpp_library"], "Library digest mismatch.")
    require(rss.get("binary_sha256") == {
        "rust": hashes["rust"], "cpp": hashes["cpp"], "cpp_asm": hashes["cpp"],
        "rust_ffi": hashes["rust_library"], "cpp_ffi": hashes["cpp_library"],
        "asm_ffi": hashes["cpp_library"],
    }, "Timing/RSS binary digest mismatch.")
    require(type(timing.get("semantic_cases_passed")) is int
            and timing["semantic_cases_passed"] == len(fixtures()), "Incomplete semantic comparison.")
    expected = {}
    for size in SIZES:
        data = fixture(size)
        expected[size] = (hashlib.sha256(data).hexdigest(), python_scan(data)[1])
    def check_fixture(row):
        require(isinstance(row, dict), "Invalid observation.")
        size = row.get("input_bytes")
        require(type(size) is int and size in expected, "Unexpected input size.")
        sha, result = expected[size]
        receipt = row.get("result")
        require(row.get("input_sha256") == sha and isinstance(receipt, dict)
                and all(type(v) is int for v in receipt.values()) and receipt == result,
                "Input or semantic result mismatch.")
        return size
    reports = timing.get("reports")
    require(isinstance(reports, list) and len(reports) == len(SIZES), "Incomplete timing reports.")
    seen_sizes = set()
    samples_count = 0
    for row in reports:
        size = check_fixture(row)
        require(size not in seen_sizes, "Duplicate timing input.")
        seen_sizes.add(size)
        n = row.get("paired_repetitions")
        require(type(n) is int and 30 <= n <= 100 and type(row.get("warmups")) is int
                and row["warmups"] == 3, "Invalid repetition count.")
        timings = row.get("timings")
        require(isinstance(timings, dict) and set(timings) == set(BACKENDS), "Incomplete backend matrix.")
        for values in timings.values():
            require(isinstance(values, dict), "Invalid timing summary.")
            samples = values.get("samples_ns")
            require(isinstance(samples, list) and len(samples) == n
                    and all(type(x) is int and 0 < x <= 10**12 for x in samples), "Invalid timing samples.")
            require(type(values.get("median_ns")) in (float, int)
                    and type(values.get("p95_ns")) is int and values == stats(samples),
                    "Timing statistics mismatch.")
            samples_count += n
    rows = rss.get("rows")
    require(isinstance(rows, list) and len(rows) == len(SIZES) * len(BACKENDS), "Incomplete RSS reports.")
    seen = set()
    for row in rows:
        size = check_fixture(row)
        backend = row.get("backend")
        require(isinstance(backend, str) and backend in BACKENDS and (size, backend) not in seen,
                "Invalid or duplicate RSS backend.")
        seen.add((size, backend))
        worker, child = row.get("worker_peak_rss_bytes"), row.get("child_peak_rss_bytes")
        require(type(worker) is int and worker > 0 and type(child) is int
                and (child > 0 if backend in CLI else child == 0), "Invalid RSS values.")
    return {"source_sha": expected_sha, "timing_samples": samples_count,
            "rss_observations": len(seen), "decision": "measurement_only"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timing", type=Path, required=True)
    parser.add_argument("--rss", type=Path, required=True)
    parser.add_argument("--source-sha", required=True)
    args = parser.parse_args()
    print(json.dumps(validate(read_report(args.timing), read_report(args.rss), args.source_sha)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
