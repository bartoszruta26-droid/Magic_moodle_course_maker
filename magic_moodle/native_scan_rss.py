"""Isolated Linux RSS observations for experimental scan backends.

Each invocation measures a fresh Python worker and its optional CLI child.
The separate process peaks are not summed: they are not simultaneous samples.
Linux ru_maxrss may include inherited high-water marks after fork/exec.
These values include process startup, fixture allocation and runtime overhead;
they are not incremental allocations or a simultaneous process-tree peak.
This is a scan-only observation, not a full-pipeline qualification.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from .native_scan_experiment import MAX_BYTES, native_scan, python_scan, rust_ffi_runner

BACKENDS = ("python", "rust", "cpp", "cpp_asm", "rust_ffi", "cpp_ffi", "asm_ffi")


def fixture(size):
    if type(size) is not int or not 1 <= size <= MAX_BYTES:
        raise ValueError("Invalid fixture size.")
    pattern = "Pytanie Żółć {=A ~B}\n".encode()
    return pattern * (size // len(pattern)) + b"a" * (size % len(pattern))


def worker(backend, size, binary=None):
    if sys.platform != "linux":
        raise RuntimeError("Linux RSS units required.")
    import resource
    data = fixture(size)
    expected = {"abi": 1, "bytes": len(data), "newlines": data.count(b"\n")}
    digest = hashlib.sha256(data).hexdigest()
    if backend == "python":
        result = python_scan(data)
    elif backend in ("rust", "cpp", "cpp_asm"):
        result = native_scan(binary, data, asm=backend == "cpp_asm")
    elif backend == "rust_ffi":
        from .native_scan_ffi import RustFFIScan
        result = rust_ffi_runner(RustFFIScan(binary))(data)
    elif backend in ("cpp_ffi", "asm_ffi"):
        from .native_cpp_ffi import CppFFIScan
        result = CppFFIScan(binary, asm=backend == "asm_ffi")(data)
    else:
        raise ValueError("Unknown backend.")
    if result != ("ok", expected):
        raise ValueError("RSS worker semantic mismatch.")
    return {"backend": backend, "input_bytes": size, "input_sha256": digest,
            "worker_peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
            "child_peak_rss_bytes": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss * 1024,
            "result": expected}


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate RSS receipt key.")
        result[key] = value
    return result


from .native_evidence_io import binary_digest, publish_report
from .native_process import run_bounded


def observe(backend, size, binary=None):
    if backend not in BACKENDS:
        raise ValueError("Unknown backend.")
    if (backend == "python") != (binary is None):
        raise ValueError("Explicit binary required for native backend only.")
    args = [sys.executable, "-m", "magic_moodle.native_scan_rss", "--worker", backend, "--size", str(size)]
    if binary is not None:
        args += ["--binary", str(Path(binary).resolve(strict=True))]
    completed = run_bounded(args, check=True, timeout=60, limit=4096)
    if len(completed.stdout) > 4096 or completed.stderr.strip():
        raise ValueError("Invalid RSS observation receipt.")
    row = json.loads(completed.stdout, object_pairs_hook=_unique_pairs)
    if not isinstance(row, dict) or set(row) != {"backend", "input_bytes", "input_sha256", "worker_peak_rss_bytes", "child_peak_rss_bytes", "result"}:
        raise ValueError("Invalid RSS observation receipt fields.")
    if row["backend"] != backend or type(row["input_bytes"]) is not int or row["input_bytes"] != size:
        raise ValueError("RSS observation identity mismatch.")
    data = fixture(size)
    if row["input_sha256"] != hashlib.sha256(data).hexdigest() or row["result"] != python_scan(data)[1]:
        raise ValueError("RSS observation semantic mismatch.")
    for key in ("worker_peak_rss_bytes", "child_peak_rss_bytes"):
        if type(row[key]) is not int or row[key] < 0:
            raise ValueError("Invalid RSS observation.")
    if not row["worker_peak_rss_bytes"]:
        raise ValueError("Missing worker RSS.")
    if backend in ("rust", "cpp", "cpp_asm") and not row["child_peak_rss_bytes"]:
        raise ValueError("Missing CLI child RSS.")
    if backend not in ("rust", "cpp", "cpp_asm") and row["child_peak_rss_bytes"] != 0:
        raise ValueError("Unexpected CLI child RSS.")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker", choices=BACKENDS)
    parser.add_argument("--size", type=int)
    parser.add_argument("--binary", type=Path)
    parser.add_argument("--rust", type=Path)
    parser.add_argument("--cpp", type=Path)
    parser.add_argument("--rust-library", type=Path)
    parser.add_argument("--cpp-library", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(args.worker, args.size, args.binary)))
        return 0
    if not all((args.rust, args.cpp, args.rust_library, args.cpp_library, args.output)):
        parser.error("All four native paths and output required.")
    paths = dict(python=None, rust=args.rust, cpp=args.cpp, cpp_asm=args.cpp,
                 rust_ffi=args.rust_library, cpp_ffi=args.cpp_library, asm_ffi=args.cpp_library)
    before = {name: binary_digest(path) for name, path in paths.items() if path is not None}
    rows = [observe(backend, size, paths[backend]) for size in (1024, 1048576, 8388608)
            for backend in BACKENDS]
    report = {"source_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "scope": "isolated_linux_worker_and_cli_child_peak_rss_not_simultaneous",
              "binary_sha256": before,
              "rows": rows, "limitations": ["ru_maxrss_may_include_inherited_high_water_mark",
                              "includes_startup_fixture_and_runtime_overhead",
                              "not_incremental_allocation_or_process_tree_peak"],
              "authorization": "none"}
    if before != {name: binary_digest(path) for name, path in paths.items() if path is not None}:
        raise ValueError("Native artifact changed during RSS measurement.")
    publish_report(args.output, report)
    print(json.dumps({"rss_observations": len(rows)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
