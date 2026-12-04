"""Measure GIFT reference and candidate peak RSS in independent processes."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import tempfile
import time

from . import gift
from .gift_comparison import REFERENCE_SHA, load_reference, outcome
from .yaml_memory import peak_rss_bytes


def worker(root, path, variant):
    if variant not in {"reference", "candidate"}:
        raise ValueError("Invalid GIFT variant.")
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 10 * 1024 * 1024:
        raise ValueError("Unsafe or oversized fixture.")
    source = path.read_text(encoding="utf-8")
    parser = load_reference(root) if variant == "reference" else gift
    before = peak_rss_bytes()
    start = time.perf_counter_ns()
    result = outcome(parser, source)
    elapsed = time.perf_counter_ns() - start
    after = peak_rss_bytes()
    if "bank" not in result or result["errors"]:
        raise ValueError("Fixture did not produce a valid bank.")
    digest = hashlib.sha256(json.dumps(result, sort_keys=True, ensure_ascii=False,
                                       allow_nan=False).encode("utf-8")).hexdigest()
    return {"peak_rss_bytes": after, "preparse_peak_rss_bytes": before,
            "peak_growth_bytes": after - before, "parse_and_normalize_ns": elapsed,
            "questions": len(result["bank"]["questions"]), "result_sha256": digest}


def measure(root, size, repetitions=5):
    if type(size) is not int or not 1 <= size <= 10000:
        raise ValueError("Invalid fixture size.")
    if type(repetitions) is not int or not 3 <= repetitions <= 30:
        raise ValueError("Invalid repetition count.")
    with tempfile.TemporaryDirectory(prefix="mm-gift-rss-") as directory:
        path = Path(directory) / "fixture.gift"
        path.write_text("\n\n".join(f"::Q{i}:: Pytanie {i} — żółć {{~%50% A ~%50% B ~ C}}"
                                      for i in range(size)), encoding="utf-8")
        samples = {"reference": [], "candidate": []}
        digests = set()
        for i in range(repetitions):
            order = list(samples) if i % 2 == 0 else list(reversed(samples))
            for variant in order:
                raw = subprocess.check_output(
                    [sys.executable, "-m", "magic_moodle.gift_memory", "--root", str(root),
                     "--worker", str(path), "--variant", variant], cwd=root, timeout=60)
                record = json.loads(raw)
                if record["questions"] != size:
                    raise ValueError("Unexpected question count.")
                samples[variant].append(record)
                digests.add(record["result_sha256"])
        if len(digests) != 1:
            raise ValueError("Different normalized GIFT output.")
        median = {key: statistics.median(row["peak_rss_bytes"] for row in values)
                  for key, values in samples.items()}
        return {"size": size, "input_bytes": path.stat().st_size, "repetitions": repetitions,
                "median_peak_rss_bytes": median, "candidate_reference_ratio": median["candidate"] / median["reference"],
                "result_sha256": digests.pop(), "samples": samples}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--worker", type=Path)
    parser.add_argument("--variant", choices=["reference", "candidate"])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    if args.worker is not None:
        if args.variant is None:
            parser.error("--worker requires --variant")
        print(json.dumps(worker(root, args.worker, args.variant)))
        return 0
    if args.output is None:
        parser.error("--output required")
    result = {"reference_sha": REFERENCE_SHA,
              "candidate_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
              "python": platform.python_version(), "platform": platform.platform(),
              "reports": [measure(root, size) for size in (100, 1000, 10000)],
              "rss_scope": "fresh_process_peak_including_imports_input_and_normalization",
              "decision": "measurement_only"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps([{k: row[k] for k in ("size", "median_peak_rss_bytes", "candidate_reference_ratio")}
                      for row in result["reports"]]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
