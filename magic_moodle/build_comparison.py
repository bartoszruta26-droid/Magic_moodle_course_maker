"""Measure clean and incremental compatibility-builder compilation."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile
import time

SOURCES = ("Makefile", "scripts/builders/build_course.c", "scripts/builders/build_mbz.c",
           "scripts/builders/build_quiz.cpp", "scripts/builders/mm_exec.h")
TARGETS = ("build_course", "build_mbz", "build_quiz")


def snapshot(root):
    records = {}
    for name in TARGETS:
        path = root / "build" / "bin" / name
        records[name] = {"mtime_ns": path.stat().st_mtime_ns,
                         "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    return records


def rebuilt(before, after):
    if set(before) != set(TARGETS) or set(after) != set(TARGETS):
        raise ValueError("Missing or unexpected builder target.")
    return sorted(name for name in TARGETS if before[name] != after[name])


def build(root):
    start = time.perf_counter_ns()
    run = subprocess.run(["make", "-j1", "builders"], cwd=root, check=True,
                         capture_output=True, text=True, timeout=120)
    return {"wall_ns": time.perf_counter_ns() - start, "stdout": run.stdout,
            "stderr": run.stderr, "targets": snapshot(root)}


def mark_changed(root, relative):
    path = root / relative
    with path.open("a", encoding="utf-8") as stream:
        stream.write("\n/* Incremental dependency probe. */\n")
    # Ensure the input timestamp is newer even on a coarse filesystem.
    # Never sleep or modify the original checkout.
    latest = max(item["mtime_ns"] for item in snapshot(root).values())
    stamp = max(time.time_ns(), latest + 1_000_000_000)
    os.utime(path, ns=(stamp, stamp))


def measure(source_root):
    root = Path(source_root).resolve()
    with tempfile.TemporaryDirectory(prefix="mm-build-") as directory:
        work = Path(directory)
        for relative in SOURCES:
            source = root / relative
            if source.is_symlink() or not source.resolve().is_relative_to(root) or not source.is_file():
                raise ValueError("Unsafe or missing build fixture: " + relative)
            dest = work / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
        clean = build(work)
        warm = build(work)
        if rebuilt(clean["targets"], warm["targets"]):
            raise ValueError("Unchanged inputs caused recompilation.")
        # Each experiment gets a fresh clean baseline in a separate phase,
        # since deliberately advanced mtimes can otherwise bias later probes.
        mark_changed(work, "scripts/builders/build_quiz.cpp")
        single = build(work)
        if rebuilt(warm["targets"], single["targets"]) != ["build_quiz"]:
            raise ValueError("Single-source dependency graph is incorrect.")
        # Reset the probe timestamp to its original baseline before measuring
        # shared-header invalidation; no production files are touched.
        shutil.copyfile(root / "scripts/builders/build_quiz.cpp",
                        work / "scripts/builders/build_quiz.cpp")
        os.utime(work / "scripts/builders/build_quiz.cpp",
                 ns=(0, 0))
        mark_changed(work, "scripts/builders/mm_exec.h")
        shared = build(work)
        if rebuilt(single["targets"], shared["targets"]) != sorted(TARGETS):
            raise ValueError("Shared-header dependency graph is incorrect.")
        return {"clean": clean, "unchanged": warm, "single_source": single,
                "shared_header": shared,
                "scope": "compatibility_launchers_only",
                "cache": "make_target_timestamp_reuse; not compiler_object_cache",
                "parallel_jobs": 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    result = measure(root)
    result["source_sha"] = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    result["platform"] = platform.platform()
    result["python"] = platform.python_version()
    result["compiler_environment"] = {key: os.environ.get(key) for key in
                                      ("CC", "CXX", "CFLAGS", "CXXFLAGS")}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n",
                           encoding="utf-8")
    print(json.dumps({key: result[key]["wall_ns"] for key in
                     ("clean", "unchanged", "single_source", "shared_header")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
