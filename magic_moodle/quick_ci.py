"""Early targeted smoke test selection. Full CI is never replaced."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import time

# Conservative explicit dependency edges for frequently changed modules.
IMPACT = {
    "magic_moodle/gift.py": ("test_gift.py", "test_moodle_api.py", "test_gift_comparison.py", "test_native_gift_experiment.py"),
    "magic_moodle/loader.py": ("test_bounded_text.py", "test_moodle_api.py"),
    "magic_moodle/bounded_yaml.py": ("test_bounded_yaml.py", "test_yaml_comparison.py", "test_moodle_api.py"),
    "magic_moodle/moodle_publish.py": ("test_moodle_api.py", "test_remote_courses.py"),
    "magic_moodle/remote_courses.py": ("test_remote_courses.py",),
    "magic_moodle/native_gift_experiment.py": ("test_native_gift_experiment.py", "test_native_gift_memory.py", "test_gift.py"),
    "magic_moodle/yaml_memory.py": ("test_yaml_memory.py", "test_native_gift_memory.py"),
    "magic_moodle/yaml_comparison.py": ("test_yaml_comparison.py",),
}


def select(paths, root):
    selected, uncovered = set(), []
    for path in sorted(set(paths)):
        if path in IMPACT:
            selected.update("tests/core/" + name for name in IMPACT[path])
        elif re.fullmatch(r"tests/core/test_[A-Za-z0-9_]+\.py", path):
            selected.add(path)
        elif not path.startswith("docs/") and path != "README.md":
            uncovered.append(path)
    existing = sorted(path for path in selected if (root/path).is_file())
    missing = sorted(selected-set(existing))
    return {"selected": existing, "unmapped": uncovered, "missing_tests": missing,
            "full_ci_required": True, "coverage_claim": "partial_early_signal_only"}


def changed_paths(base, head, root):
    if any(not isinstance(sha,str) or not re.fullmatch(r"[a-f0-9]{40}",sha) for sha in (base,head)):
        return None
    if base=="0"*40:
        return None
    try:
        raw=subprocess.check_output(["git","diff","--name-only","-z",base,head,"--"],cwd=root,stderr=subprocess.DEVNULL)
        return [s for s in raw.decode("utf-8").split("\0") if s]
    except (subprocess.CalledProcessError,UnicodeError):
        return None


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base",required=True)
    parser.add_argument("--head",required=True)
    parser.add_argument("--run",action="store_true")
    args=parser.parse_args()
    root=Path.cwd()
    paths=changed_paths(args.base,args.head,root)
    if paths is None:
        print(json.dumps({"status":"base_unavailable","full_ci_required":True}))
        return 0
    report=select(paths,root)
    print(json.dumps(report,ensure_ascii=False),flush=True)
    if args.run and report["selected"]:
        start=time.perf_counter_ns()
        result=subprocess.run([sys.executable,"-m","pytest","-q",*report["selected"]],cwd=root)
        print(json.dumps({"targeted_test_seconds":(time.perf_counter_ns()-start)/1e9,
                          "returncode":result.returncode,"full_ci_required":True}),flush=True)
        return result.returncode
    return 0


if __name__=="__main__":
    raise SystemExit(main())
