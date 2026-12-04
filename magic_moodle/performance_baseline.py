"""Offline synthetic Python reference workload profiler for MM-0.2.2-1.1."""
from __future__ import annotations

import argparse
import cProfile
from dataclasses import asdict
import hashlib
import io
import json
import math
from pathlib import Path
import platform
import pstats
import re
import statistics
import tempfile
import time
import zipfile

import yaml

from .backup_inspect import inspect_backup
from .course_export import to_course_json
from .gift import parse_gift, validate_question_bank
from .markdown import render_markdown
from .models import Activity, Course, Section

WORKLOADS = ("gift", "markdown", "yaml", "archive", "manifest")


def _digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     allow_nan=False).encode("utf-8")).hexdigest()


def fixture(kind: str, size: int, root: Path):
    """Return one deterministic operation and input size; setup is not timed."""
    if type(size) is not int or not 1 <= size <= 10000:
        raise ValueError("Synthetic size must be in 1..10000.")
    if kind == "gift":
        text = "\n\n".join(f"::Q{i}:: Pytanie {i} — żółć {{~%50% A ~%50% B ~ C}}" for i in range(size))
        def operation():
            bank = parse_gift(text)
            if validate_question_bank(bank) or len(bank.questions) != size:
                raise ValueError("GIFT reference result failed validation.")
            return bank
        return operation, len(text.encode())
    if kind == "markdown":
        text = "\n\n".join(f"## Temat {i}\n\n**Żółć** i [źródło](https://example.invalid/{i})." for i in range(size))
        return lambda: render_markdown(text), len(text.encode())
    if kind == "yaml":
        text = yaml.safe_dump({"sections": [{"id": i, "name": f"Żółć {i}"} for i in range(size)]},
                              allow_unicode=True)
        return lambda: yaml.safe_load(text), len(text.encode())
    if kind == "manifest":
        activities = tuple(Activity("page", f"page-{i}", f"Temat {i}",
                                    content={"page.md": "Żółć"}) for i in range(size))
        course = Course(root, "Benchmark", "BENCH", {}, (Section("1", "Tematy", root, activities),))
        # The canonical IR has no meaningful single byte size before serialization.
        return lambda: to_course_json(course), None
    if kind == "archive":
        archive = root / "synthetic.mbz"
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as z:
            def write_member(name, content):
                # Stable archive bytes across processes and wall-clock boundaries.
                info = zipfile.ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, content)
            write_member("moodle_backup.xml", "<moodle_backup><original_course_id>3</original_course_id>"
                         "<setting><name>users</name><value>0</value></setting></moodle_backup>")
            write_member("course/course.xml", '<course id="3"/>')
            entries = "".join(f"<file><filename>file-{i}.txt</filename><filesize>0</filesize></file>"
                              for i in range(size))
            write_member("files.xml", "<files>" + entries + "</files>")
        length = archive.stat().st_size
        with archive.open("rb") as stream:
            digest = hashlib.sha256(stream.read()).hexdigest()
        (root / "manifest.json").write_text(json.dumps({
            "format": "magic-moodle-native-backup-v1", "status": "native_created",
            "profile": "full", "users": False, "threshold_bytes": 100,
            "courseid": 3, "archive": archive.name, "bytes": length,
            "sha256": digest, "excluded_resources": [],
        }), encoding="utf-8")
        return lambda: inspect_backup(root), length
    raise ValueError("Unknown workload.")


def _result_digest(result):
    if hasattr(result, "__dataclass_fields__"):
        result = asdict(result)
    return _digest(result)


def _rss_bytes():
    try:
        import resource
    except ImportError:
        return None
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if platform.system() == "Linux":
        return value * 1024
    if platform.system() == "Darwin":
        return value
    return None


def _stats(values):
    return {"samples_ns": values, "median_ns": statistics.median(values),
            "p95_ns": sorted(values)[math.ceil(.95 * len(values)) - 1],
            "p95_small_sample_estimate": len(values) < 30}


def measure(kind: str, size: int, source_sha: str, *, warmups: int = 3,
            repetitions: int = 10, profile: bool = False) -> dict:
    if not isinstance(source_sha, str) or not re.fullmatch(r"[a-f0-9]{40}", source_sha):
        raise ValueError("A full source SHA is required.")
    if type(warmups) is not int or type(repetitions) is not int or not 0 <= warmups <= 10 or not 1 <= repetitions <= 100:
        raise ValueError("Invalid sample configuration.")
    with tempfile.TemporaryDirectory(prefix="mm-benchmark-") as directory:
        operation, input_bytes = fixture(kind, size, Path(directory))
        expected = None
        wall, cpu = [], []
        for i in range(1 + warmups + repetitions):
            before_wall = time.perf_counter_ns()
            before_cpu = time.process_time_ns()
            value = operation()
            elapsed_cpu = time.process_time_ns() - before_cpu
            elapsed_wall = time.perf_counter_ns() - before_wall
            digest = _result_digest(value)
            if expected is not None and digest != expected:
                raise ValueError("Non-deterministic reference result.")
            expected = digest
            del value
            if i == 0:
                first = {"wall_ns": elapsed_wall, "cpu_ns": elapsed_cpu}
            elif i > warmups:
                wall.append(elapsed_wall)
                cpu.append(elapsed_cpu)
        rss = _rss_bytes()
        hotspots = None
        if profile:
            profiler = cProfile.Profile()
            profiler.runcall(operation)
            stream = io.StringIO()
            pstats.Stats(profiler, stream=stream).strip_dirs().sort_stats("cumulative").print_stats(20)
            hotspots = stream.getvalue()
    return {"schema_version": 1, "source_sha": source_sha, "workload": kind,
            "synthetic": True, "size": size, "input_bytes": input_bytes,
            "first_call": first, "warmups": warmups, "repetitions": repetitions,
            "wall": _stats(wall), "cpu": _stats(cpu), "result_sha256": expected,
            "process_peak_rss_bytes": rss, "network_used": False,
            "first_call_cache_controlled": False, "profile_cumulative": hotspots,
            "environment": {"python": platform.python_version(), "platform": platform.platform(),
                            "machine": platform.machine(), "yaml": yaml.__version__}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workload", choices=WORKLOADS, required=True)
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--warmups", type=int, default=3)
    parser.add_argument("--repetitions", type=int, default=10)
    parser.add_argument("--profile", action="store_true")
    args = parser.parse_args()
    print(json.dumps(measure(args.workload, args.size, args.source_sha, warmups=args.warmups,
                             repetitions=args.repetitions, profile=args.profile),
                     ensure_ascii=False, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
