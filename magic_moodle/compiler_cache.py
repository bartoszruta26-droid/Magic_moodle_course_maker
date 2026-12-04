"""Measure cold/warm ccache compilation of existing compatibility launchers."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

from .build_comparison import SOURCES, snapshot


def run_build(root, env, flags=None):
    command = ["make", "-j1", "builders", "CC=ccache cc", "CXX=ccache c++"]
    if flags is not None:
        command.extend(["CFLAGS=" + flags + " -Wall -Wextra -Werror -std=c11",
                        "CXXFLAGS=" + flags + " -Wall -Wextra -Werror -std=c++17"])
    start = time.perf_counter_ns()
    run = subprocess.run(command, cwd=root, env=env, check=True, capture_output=True,
                         text=True, timeout=120)
    return {"wall_ns": time.perf_counter_ns() - start, "targets": snapshot(root),
            "output": run.stdout}


def hashes(build):
    return {key: value["sha256"] for key, value in build["targets"].items()}


def stats(env):
    raw = subprocess.check_output(["ccache", "--print-stats"], env=env, text=True, timeout=30)
    counters = {}
    for line in raw.splitlines():
        key, value = line.split("\t", 1)
        counters[key] = int(value)
    return counters


def hits(values):
    return values.get("direct_cache_hit", 0) + values.get("preprocessed_cache_hit", 0)


def verify_cache(cold, warm, changed):
    if cold.get("cache_miss", 0) < 3 or hits(warm) - hits(cold) < 3:
        raise ValueError("Expected three cold misses and three warm cache hits.")
    if changed.get("cache_miss", 0) - cold.get("cache_miss", 0) < 3:
        raise ValueError("Changed optimization flags did not invalidate cache entries.")


def measure(root):
    root = Path(root).resolve()
    if shutil.which("ccache") is None:
        raise RuntimeError("ccache executable required; no installation attempted.")
    with tempfile.TemporaryDirectory(prefix="mm-ccache-") as directory:
        work = Path(directory) / "source"
        work.mkdir()
        for relative in SOURCES:
            source = root / relative
            if source.is_symlink() or not source.resolve().is_relative_to(root) or not source.is_file():
                raise ValueError("Unsafe build fixture.")
            dest = work / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
        env = dict(os.environ, CCACHE_DIR=str(Path(directory) / "cache"),
                   CCACHE_CONFIGPATH=str(Path(directory) / "ccache.conf"))
        Path(env["CCACHE_CONFIGPATH"]).write_text("max_size = 100M\n", encoding="utf-8")
        for key in ("CCACHE_DISABLE", "CCACHE_READONLY", "CCACHE_RECACHE", "CCACHE_NODIRECT"):
            env.pop(key, None)
        # ccache caches object compilation, not a combined compile/link command.
        # Split the local fixture only; the production Makefile is unchanged.
        makefile = work / "Makefile"
        makefile.write_text("""CC ?= cc
CXX ?= c++
CFLAGS ?= -O2 -Wall -Wextra -Werror -std=c11
CXXFLAGS ?= -O2 -Wall -Wextra -Werror -std=c++17
.PHONY: builders
builders: build/bin/build_course build/bin/build_mbz build/bin/build_quiz
build/bin:
\tmkdir -p $@
build/bin/build_course.o: scripts/builders/build_course.c scripts/builders/mm_exec.h | build/bin
\t$(CC) $(CFLAGS) -c $< -o $@
build/bin/build_mbz.o: scripts/builders/build_mbz.c scripts/builders/mm_exec.h | build/bin
\t$(CC) $(CFLAGS) -c $< -o $@
build/bin/build_quiz.o: scripts/builders/build_quiz.cpp scripts/builders/mm_exec.h | build/bin
\t$(CXX) $(CXXFLAGS) -c $< -o $@
build/bin/build_course: build/bin/build_course.o
\tcc $< -o $@
build/bin/build_mbz: build/bin/build_mbz.o
\tcc $< -o $@
build/bin/build_quiz: build/bin/build_quiz.o
\tc++ $< -o $@
""", encoding="utf-8")
        cold = run_build(work, env)
        cold_stats = stats(env)
        shutil.rmtree(work / "build")
        warm = run_build(work, env)
        warm_stats = stats(env)
        if hashes(cold) != hashes(warm):
            raise ValueError("Warm-cache binaries differ from cold binaries.")
        shutil.rmtree(work / "build")
        changed = run_build(work, env, "-O0")
        changed_stats = stats(env)
        verify_cache(cold_stats, warm_stats, changed_stats)
        return {"cold": cold, "warm": warm, "changed_flags": changed,
                "cold_stats": cold_stats, "warm_stats": warm_stats, "changed_stats": changed_stats,
                "scope": "temporary_split_compile_link_fixture", "production_makefile_changed": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = measure(args.root)
    report["source_sha"] = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=args.root, text=True).strip()
    report["ccache_version"] = subprocess.check_output(["ccache", "--version"], text=True).splitlines()[0]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key]["wall_ns"] for key in ("cold", "warm", "changed_flags")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
