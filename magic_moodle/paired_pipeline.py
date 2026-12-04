"""Paired offline pipeline benchmark isolating the GIFT parser replacement."""
from __future__ import annotations

import argparse
from contextlib import ExitStack, contextmanager
import json
from pathlib import Path
import platform
import subprocess
import tempfile
from unittest.mock import patch

from . import draft_pipeline, gift, moodle_publish
from .gift_comparison import REFERENCE_SHA, load_reference
from .pipeline_baseline import make_fixture, observe, stats


@contextmanager
def parser_variant(parser):
    # Both production call sites import functions directly. Only substitute
    # these bindings in this single-process synthetic experiment.
    with ExitStack() as stack:
        for module in (draft_pipeline, moodle_publish):
            for name in ("parse_gift", "validate_question_bank"):
                stack.enter_context(patch.object(module, name, getattr(parser, name)))
        stack.enter_context(patch.object(moodle_publish, "GiftParseError", parser.GiftParseError))
        yield


def measure(reference, source_sha, questions, repetitions=30):
    if type(questions) is not int or not 1 <= questions <= 250:
        raise ValueError("Invalid pilot quiz size.")
    if type(repetitions) is not int or not 1 <= repetitions <= 100:
        raise ValueError("Invalid sample count.")
    with tempfile.TemporaryDirectory(prefix="mm-paired-draft-") as directory:
        root = Path(directory)
        source, bank, resource = make_fixture(root, questions)
        samples = {"reference": [], "candidate": []}
        first_calls, expected = {}, None
        variants = {"reference": reference, "candidate": gift}
        for index in range(repetitions + 4):
            order = list(variants) if index % 2 == 0 else list(reversed(variants))
            for key in order:
                with parser_variant(variants[key]):
                    row = observe(root, source, bank, resource, source_sha)
                if row["questions"] != questions:
                    raise ValueError("Question count differs from the fixture.")
                if expected is None:
                    expected = row["artifacts"]
                if row["artifacts"] != expected:
                    raise ValueError("Paired draft artifact hashes differ.")
                if index == 0:
                    first_calls[key] = row["wall_ns"]
                elif index >= 4:
                    samples[key].append(row)
        values = {key: {"wall": stats([r["wall_ns"] for r in rows]),
                        "cpu": stats([r["cpu_ns"] for r in rows])}
                  for key, rows in samples.items()}
        old, new = values["reference"]["wall"], values["candidate"]["wall"]
        speedup = old["median_ns"] / new["median_ns"]
        tail = new["p95_ns"] / old["p95_ns"]
        return {"questions": questions, "warmups": 3, "paired_repetitions": repetitions,
                "first_calls_ns": first_calls, "variants": values, "median_speedup": speedup,
                "candidate_p95_ratio": tail, "artifact_sha256": expected,
                "p95_small_sample": repetitions < 30,
                "time_threshold_met": repetitions >= 30 and speedup >= 1.20 and tail <= 1.05,
                "cache_conditions": "first_call_and_warm_not_controlled_cold",
                "rss_comparison": None,
                "scope": "same_offline_pipeline_only_GIFT_parser_swapped"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    reference = load_reference(root)
    result = {"reference_parser_sha": REFERENCE_SHA, "pipeline_sha": sha,
              "python": platform.python_version(), "platform": platform.platform(),
              "reports": [measure(reference, sha, count) for count in (10, 100, 250)],
              "decision": "measurement_only_no_native_activation"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps([{key: row[key] for key in ("questions", "median_speedup", "candidate_p95_ratio", "time_threshold_met")}
                      for row in result["reports"]]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
