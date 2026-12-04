"""Fresh-process RSS and post-optimization Python hotspot inventory."""
from __future__ import annotations

import argparse
import cProfile
from dataclasses import asdict
import hashlib
import io
import json
from pathlib import Path
import platform
import pstats
import statistics
import subprocess
import sys
import tempfile
import time

from . import gift
from .native_gift_experiment import NativeLibrary
from .yaml_memory import peak_rss_bytes


def source_for(size):
    if type(size) is not int or not 1 <= size <= 10000:
        raise ValueError("Invalid fixture size.")
    return "\n\n".join(f"::Q{i}:: Pytanie {i} — żółć {{~%50% A ~%50% B ~ C}}" for i in range(size))


def worker(path, library=None):
    if path.stat().st_size > 5 * 1024 * 1024:
        raise ValueError("Fixture size limit.")
    source = path.read_text(encoding="utf-8")
    parse = gift.parse_gift if library is None else NativeLibrary(library).parse
    before = peak_rss_bytes()
    start = time.perf_counter_ns()
    bank = parse(source)
    errors = gift.validate_question_bank(bank)
    elapsed = time.perf_counter_ns() - start
    after = peak_rss_bytes()
    digest = hashlib.sha256(json.dumps({"bank": asdict(bank), "errors": errors},
                                       ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    if errors:
        raise ValueError("Unexpected validation errors.")
    return {"peak_rss_bytes": after, "preparse_peak_rss_bytes": before,
            "elapsed_ns": elapsed, "questions": len(bank.questions), "result_sha256": digest}


def measure(size, libraries, repetitions=5):
    with tempfile.TemporaryDirectory(prefix="mm-gift-rss-") as directory:
        path = Path(directory) / "gift.txt"
        path.write_text(source_for(size), encoding="utf-8")
        variants = {"python": None, **libraries}
        samples = {key: [] for key in variants}
        for i in range(repetitions):
            keys = list(variants)
            keys = keys[i % len(keys):] + keys[:i % len(keys)]
            for key in keys:
                args = [sys.executable, "-m", "magic_moodle.native_gift_memory", "--worker", str(path)]
                if variants[key] is not None:
                    args.extend(["--library", str(variants[key].resolve(strict=True))])
                result = json.loads(subprocess.check_output(args, timeout=30))
                if result["questions"] != size:
                    raise ValueError("Invalid fixture result.")
                samples[key].append(result)
        hashes = {x["result_sha256"] for rows in samples.values() for x in rows}
        if len(hashes) != 1:
            raise ValueError("Fresh-process semantic mismatch.")
        medians = {k: statistics.median(x["peak_rss_bytes"] for x in rows) for k, rows in samples.items()}
        return {"size": size, "samples": samples, "median_peak_rss_bytes": medians,
                "candidate_python_rss_ratios": {k: v / medians["python"] for k, v in medians.items() if k != "python"},
                "result_sha256": hashes.pop()}


def profile_python(size):
    source = source_for(size)
    profiler = cProfile.Profile()
    def operation():
        return gift.validate_question_bank(gift.parse_gift(source))
    profiler.runcall(operation)
    stream = io.StringIO()
    pstats.Stats(profiler, stream=stream).strip_dirs().sort_stats("cumulative").print_stats(30)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker", type=Path)
    parser.add_argument("--library", type=Path)
    for name in ("rust", "cpp", "sse2", "asm"):
        parser.add_argument("--" + name, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker is not None:
        print(json.dumps(worker(args.worker, args.library)))
        return 0
    if args.output is None or args.rust is None or args.cpp is None:
        parser.error("--output, --rust and --cpp required")
    libraries = {k: getattr(args,k) for k in ("rust","cpp","sse2","asm") if getattr(args,k) is not None}
    reports = [measure(size, libraries) for size in (100,1000,10000)]
    result = {"source_sha": subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
              "python": platform.python_version(), "platform": platform.platform(),
              "repetitions": 5, "rss_scope": "fresh_process_peak_including_imports_input_and_library_load",
              "reports": reports, "optimized_python_profile_10000": profile_python(10000)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(json.dumps([{"size": r["size"], "median_peak_rss_bytes": r["median_peak_rss_bytes"],
                       "candidate_python_rss_ratios": r["candidate_python_rss_ratios"]} for r in reports]))
    print(result["optimized_python_profile_10000"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
