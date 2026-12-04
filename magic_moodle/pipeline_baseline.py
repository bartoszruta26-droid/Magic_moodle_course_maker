"""Measure the actual offline Markdown-to-Moodle draft preparation pipeline."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import shutil
import statistics
import subprocess
import tempfile
import time

from .draft_pipeline import prepare_draft
from .yaml_memory import peak_rss_bytes


def make_fixture(root, questions):
    source = root / "source"
    source.mkdir()
    outline = source / "course.md"
    outline.write_text("## Moduł 1. Pilot\n### 1.1. Test\n", encoding="utf-8")
    (source / "1_1_test.md").write_text(
        "# Test\n\n" + "\n\n".join(f"Treść **kontrolna** {i}: Żółć." for i in range(questions)),
        encoding="utf-8")
    gift = source / "questions.gift"
    gift.write_text("\n".join(f"::p{i}:: Pytanie {i} {{~%50%A ~%50%B ~%0%C}}"
                              for i in range(questions)) + "\n", encoding="utf-8")
    resource = source / "fixture.txt"
    resource.write_bytes(b"0123456789abcdef" * 256)
    return outline, gift, resource


def observe(root, source, gift, resource, source_sha):
    destination = root / "out"
    start_cpu = time.process_time_ns()
    start = time.perf_counter_ns()
    result = prepare_draft(source, destination, short_name="MM-PILOT-BENCH",
                           category_id=2, source_sha=source_sha,
                           gift=gift, resource=resource)
    elapsed = time.perf_counter_ns() - start
    cpu = time.process_time_ns() - start_cpu
    if (result["status"] != "prepared" or result["visible"] != 0 or result["remote_writes"] != 0 or
        result["activity_types"] != {"book": 1, "file": 1, "quiz": 1}):
        raise ValueError("Unexpected draft outcome: " + str(result["errors"]))
    artifacts = {}
    for name in ("course.json", "publish-plan.json", "questions.xml"):
        digest = hashlib.sha256((destination / name).read_bytes()).hexdigest()
        if result["artifacts"].get(name) != digest:
            raise ValueError("Draft artifact hash mismatch: " + name)
        artifacts[name] = digest
    from xml.etree import ElementTree as ET
    question_count = len(ET.parse(destination / "questions.xml").getroot().findall("question[@type='multichoice']"))
    shutil.rmtree(destination)
    return {"wall_ns": elapsed, "cpu_ns": cpu, "artifacts": artifacts, "questions": question_count}


def stats(samples):
    return {"samples_ns": samples, "median_ns": statistics.median(samples),
            "p95_ns": sorted(samples)[math.ceil(.95 * len(samples)) - 1]}


def measure(questions, source_sha, repetitions=30):
    if type(questions) is not int or not 1 <= questions <= 250:
        raise ValueError("Draft quiz size must be 1..250.")
    if type(repetitions) is not int or not 1 <= repetitions <= 100:
        raise ValueError("Invalid repetition count.")
    with tempfile.TemporaryDirectory(prefix="mm-pipeline-bench-") as directory:
        root = Path(directory)
        source, gift, resource = make_fixture(root, questions)
        first = observe(root, source, gift, resource, source_sha)
        samples = []
        for i in range(3 + repetitions):
            result = observe(root, source, gift, resource, source_sha)
            if (result["artifacts"] != first["artifacts"] or
                result["questions"] != questions or first["questions"] != questions):
                raise ValueError("Offline draft output is not repeatable.")
            if i >= 3:
                samples.append(result)
        return {"source_sha": source_sha, "questions": questions, "warmups": 3,
                "repetitions": repetitions, "first_call_ns": first["wall_ns"],
                "wall": stats([x["wall_ns"] for x in samples]),
                "cpu": stats([x["cpu_ns"] for x in samples]),
                "peak_rss_bytes": peak_rss_bytes(), "artifacts": first["artifacts"],
                "p95_small_sample": repetitions < 30,
                "cache_conditions": "first_call_then_warm_not_controlled_filesystem_cold",
                "scope": "offline_draft_only_no_MBZ_no_network"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--questions", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--repetitions", type=int, default=30)
    args = parser.parse_args()
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    result = measure(args.questions, sha, args.repetitions)
    result["platform"] = platform.platform()
    result["python"] = platform.python_version()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("questions", "first_call_ns", "wall", "peak_rss_bytes")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
