"""Compare safe YAML loaders without changing the production loader."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import platform
import statistics
import subprocess
import time

import yaml


def outcome(loader, source):
    try:
        return ("ok", yaml.load(source, Loader=loader))
    except yaml.YAMLError:
        return ("yaml_error", None)


def cases():
    return [
        "", "null", "name: Żółć", "yes: on\nno: off", "date: 2026-12-04",
        "hex: 0xff\nfloat: 1.25", "a: &a [1, 2]\nb: *a",
        "a: 1\na: 2", "a: [1, 2", "a: !!python/object/apply:os.system ['echo unsafe']",
        "a: !!unknown value", "a: |\n  tekst\n  następny", "a: \\x00",
        "defaults: &d {x: 1}\nitem: {<<: *d, y: 2}",
        "a: &self [*self]", "a: .nan\nb: -0.0", b"name: \xff",
        "a: 1\n---\nb: 2", "a: {x: 1, y: true}", "list: [null, true, false]",
    ]


def semantic_equal(left, right, *, max_nodes=200000):
    """Compare exact types, ordered mapping entries and alias/cycle topology.

    Iterate rather than recursively expanding aliases. This is a benchmark
    verifier, not a production YAML loader or a bound on parser allocations.
    """
    pending = [(left, right)]
    left_to_right, right_to_left = {}, {}
    visits = 0
    while pending:
        a, b = pending.pop()
        visits += 1
        if visits > max_nodes:
            raise ValueError("Semantic comparison node budget exceeded.")
        if type(a) is not type(b):
            return False
        if isinstance(a, (dict, list, tuple, set)):
            aid, bid = id(a), id(b)
            if aid in left_to_right or bid in right_to_left:
                if left_to_right.get(aid) != bid or right_to_left.get(bid) != aid:
                    return False
                continue
            left_to_right[aid], right_to_left[bid] = bid, aid
            if len(a) != len(b):
                return False
            if isinstance(a, dict):
                for (ak, av), (bk, bv) in zip(a.items(), b.items()):
                    pending.extend(((ak, bk), (av, bv)))
            elif isinstance(a, set):
                # Safe YAML sets contain hashable scalar keys; compare type
                # as well as equality (True and 1 are not interchangeable).
                if {(type(v), repr(v)) for v in a} != {(type(v), repr(v)) for v in b}:
                    return False
            else:
                pending.extend(zip(a, b))
        elif isinstance(a, float):
            if math.isnan(a) or math.isnan(b):
                if not (math.isnan(a) and math.isnan(b)):
                    return False
            elif a != b or (a == 0 and math.copysign(1, a) != math.copysign(1, b)):
                return False
        elif a != b:
            return False
    return True


def compare_semantics(reference, candidate, inputs):
    count = 0
    for i, source in enumerate(inputs):
        a, b = outcome(reference, source), outcome(candidate, source)
        if not semantic_equal(a, b):
            raise ValueError(f"YAML semantic mismatch at case {i}")
        count += 1
    return count


def stats(samples):
    return {"median_ns": statistics.median(samples),
            "p95_ns": sorted(samples)[math.ceil(.95 * len(samples)) - 1],
            "samples_ns": samples}


def paired(reference, candidate, size, repetitions=30):
    if type(size) is not int or not 1 <= size <= 10000 or type(repetitions) is not int or not 30 <= repetitions <= 100:
        raise ValueError("Invalid benchmark configuration.")
    source = yaml.safe_dump({"sections": [{"id": i, "name": f"Żółć {i}"} for i in range(size)]},
                            allow_unicode=True)
    expected = yaml.load(source, Loader=reference)
    times = [[], []]
    for i in range(3 + repetitions):
        for j in ([0, 1] if i % 2 == 0 else [1, 0]):
            start = time.perf_counter_ns()
            value = yaml.load(source, Loader=(reference, candidate)[j])
            elapsed = time.perf_counter_ns() - start
            if not semantic_equal(value, expected):
                raise ValueError("Timed YAML output mismatch.")
            if i >= 3:
                times[j].append(elapsed)
    old, new = map(stats, times)
    speedup = old["median_ns"] / new["median_ns"]
    p95ratio = new["p95_ns"] / old["p95_ns"]
    return {"size": size, "input_bytes": len(source.encode()), "reference": old, "candidate": new,
            "median_speedup": speedup, "candidate_p95_ratio": p95ratio,
            "time_threshold_met": speedup >= 1.20 and p95ratio <= 1.05}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    candidate = getattr(yaml, "CSafeLoader", None)
    if candidate is None:
        raise SystemExit("CSafeLoader unavailable; no comparison performed.")
    # Only Git-tracked YAML files in the representative MED.10 course.
    names = subprocess.check_output(["git", "ls-files", "-z", "--", "courses/03-kurs-masazysta-med10"],
                                    cwd=root).decode().split("\0")
    inputs = cases()
    count = 0
    for name in names:
        if not name.endswith((".yaml", ".yml")):
            continue
        path = root / name
        if path.is_symlink() or not path.resolve().is_relative_to(root) or path.stat().st_size > 2 * 1024 * 1024:
            raise ValueError("Unsafe fixture path or size.")
        inputs.append(path.read_text(encoding="utf-8"))
        count += 1
    passed = compare_semantics(yaml.SafeLoader, candidate, inputs)
    result = {"source_sha": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
              "python": platform.python_version(), "platform": platform.platform(), "pyyaml": yaml.__version__,
              "reference": "SafeLoader", "candidate": "CSafeLoader", "semantic_cases_passed": passed,
              "repository_files": count, "warmups": 3, "paired_repetitions": 30,
              "reports": [paired(yaml.SafeLoader, candidate, size) for size in (100, 1000, 10000)],
              "rss_comparison": None, "exact_error_message_equivalence": False,
              "decision": "experiment_only_no_production_change"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"semantic_cases_passed": passed, "reports": [{k: r[k] for k in ("size", "median_speedup", "candidate_p95_ratio", "time_threshold_met")} for r in result["reports"]]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
