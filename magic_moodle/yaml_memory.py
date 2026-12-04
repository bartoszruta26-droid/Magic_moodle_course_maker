"""Isolated-process RSS comparison for safe YAML loaders (Linux/macOS)."""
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

import yaml


def peak_rss_bytes():
    import resource
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform.startswith("linux"):
        return peak * 1024
    if sys.platform == "darwin":
        return peak
    raise RuntimeError("RSS units not supported on this platform.")


def worker(path, loader_name):
    if loader_name not in {"SafeLoader", "CSafeLoader"}:
        raise ValueError("Unsupported safe loader.")
    if path.stat().st_size > 2 * 1024 * 1024:
        raise ValueError("Fixture exceeds loader size limit.")
    source = path.read_text(encoding="utf-8")
    loader = getattr(yaml, loader_name, None)
    if loader is None:
        raise RuntimeError("Requested safe loader unavailable.")
    before = peak_rss_bytes()
    start = time.perf_counter_ns()
    result = yaml.load(source, Loader=loader)
    elapsed = time.perf_counter_ns() - start
    after = peak_rss_bytes()
    digest = hashlib.sha256(json.dumps(result, ensure_ascii=False, sort_keys=True,
                                       allow_nan=False).encode("utf-8")).hexdigest()
    return {"peak_rss_bytes": after, "preparse_peak_rss_bytes": before,
            "peak_growth_bytes": after - before, "parse_ns": elapsed, "result_sha256": digest}


def measure(size, repetitions=5):
    if type(size) is not int or not 1 <= size <= 10000 or type(repetitions) is not int or not 3 <= repetitions <= 30:
        raise ValueError("Invalid fixture size or repetition count.")
    with tempfile.TemporaryDirectory(prefix="mm-yaml-rss-") as directory:
        path = Path(directory) / "fixture.yaml"
        path.write_text(yaml.safe_dump({"sections": [{"id": i, "name": f"Żółć {i}"} for i in range(size)]},
                                      allow_unicode=True), encoding="utf-8")
        samples = {"SafeLoader": [], "CSafeLoader": []}
        hashes = set()
        for i in range(repetitions):
            order = list(samples) if i % 2 == 0 else list(reversed(samples))
            for loader in order:
                raw = subprocess.check_output([sys.executable, "-m", "magic_moodle.yaml_memory",
                                               "--worker", str(path), "--loader", loader], timeout=30)
                record = json.loads(raw)
                hashes.add(record["result_sha256"])
                samples[loader].append(record)
        if len(hashes) != 1:
            raise ValueError("Different YAML output in isolated processes.")
        median = {loader: statistics.median(r["peak_rss_bytes"] for r in rows)
                  for loader, rows in samples.items()}
        return {"size": size, "input_bytes": path.stat().st_size, "repetitions": repetitions,
                "samples": samples, "median_peak_rss_bytes": median,
                "candidate_reference_ratio": median["CSafeLoader"] / median["SafeLoader"],
                "result_sha256": hashes.pop()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker", type=Path)
    parser.add_argument("--loader", choices=["SafeLoader", "CSafeLoader"])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.worker is not None:
        if args.loader is None:
            parser.error("--worker requires --loader")
        print(json.dumps(worker(args.worker, args.loader)))
        return 0
    if args.output is None:
        parser.error("--output required")
    result = {"source_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "python": platform.python_version(), "platform": platform.platform(),
              "pyyaml": yaml.__version__, "reports": [measure(size) for size in (100, 1000, 10000)],
              "rss_scope": "fresh_process_peak_including_imports_and_input_read",
              "decision": "measurement_only"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps([{"size": r["size"], "median_peak_rss_bytes": r["median_peak_rss_bytes"],
                       "candidate_reference_ratio": r["candidate_reference_ratio"]} for r in result["reports"]]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
