"""Measure bounded LibYAML on actual full-course loading, without changing defaults."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import statistics
import subprocess
import time
from unittest.mock import patch

from . import loader
from .bounded_yaml import load_bounded_mapping
from .course_export import to_course_json


def load_candidate(root):
    def read_yaml(path):
        source=loader._read_text(path,max_bytes=2*1024*1024)
        return load_bounded_mapping(source,backend="c")
    # Benchmark-only local substitution, no concurrent calls or production mutation.
    with patch.object(loader,"_read_yaml",read_yaml):
        return loader.load_course(root)


def compare(root,repetitions=10):
    reference=loader.load_course(root)
    expected=to_course_json(reference)
    if to_course_json(load_candidate(root))!=expected:
        raise ValueError("Full course manifest mismatch.")
    samples={"reference":[],"bounded_native":[]}
    funcs={"reference":loader.load_course,"bounded_native":load_candidate}
    for i in range(repetitions+3):
        keys=list(funcs)
        if i%2: keys.reverse()
        for key in keys:
            start=time.perf_counter_ns()
            course=funcs[key](root)
            elapsed=time.perf_counter_ns()-start
            if to_course_json(course)!=expected:
                raise ValueError("Timed manifest mismatch.")
            if i>=3:
                samples[key].append(elapsed)
    stats={key:{"samples_ns":values,"median_ns":statistics.median(values),
                "p95_estimate_ns":max(values)} for key,values in samples.items()}
    old,new=stats["reference"],stats["bounded_native"]
    return {"course":root.name,"sections":reference.section_count,"activities":reference.activity_count,
            "manifest_sha256":hashlib.sha256(expected.encode()).hexdigest(),"warmups":3,
            "paired_repetitions":repetitions,"p95_small_sample_estimate":True,
            "stats":stats,"median_speedup":old["median_ns"]/new["median_ns"],
            "candidate_p95_estimate_ratio":new["p95_estimate_ns"]/old["p95_estimate_ns"]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--course",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    report=compare(args.course.resolve())
    result={"source_sha":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
            "python":platform.python_version(),"platform":platform.platform(),"report":report,
            "decision":"experiment_only_no_production_change"}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="stats"}))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
