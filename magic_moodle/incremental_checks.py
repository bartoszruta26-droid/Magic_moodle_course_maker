"""Conservative, advisory Python import impact analysis; full CI remains required."""
from __future__ import annotations

import argparse
import ast
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import time

PACKAGES = ("magic_moodle", "api", "webui", "tui", "desktopgui")
TEST_ROOT = "tests/core"


def module_name(path):
    parts = Path(path).with_suffix("").parts
    return ".".join(parts[:-1] if parts[-1] == "__init__" else parts)


def parents(name):
    parts = name.split(".")
    return {".".join(parts[:i]) for i in range(1, len(parts) + 1)}


def imports(source, package, known):
    tree = ast.parse(source)
    found, dynamic = set(), False
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                if not package:
                    dynamic = True
                    continue
                try:
                    base = importlib.util.resolve_name("." * node.level + base, package)
                except ImportError:
                    dynamic = True
                    continue
            if base:
                names.append(base)
                names.extend(base + "." + alias.name for alias in node.names if alias.name != "*")
        elif isinstance(node, ast.Call):
            fn = node.func
            if ((isinstance(fn, ast.Name) and fn.id in {"__import__", "exec", "eval"}) or
                (isinstance(fn, ast.Attribute) and fn.attr in {"import_module", "exec_module"})):
                dynamic = True
        for name in names:
            found.update(parents(name) & known)
    return found, dynamic


def files_under(root, relative):
    directory = root / relative
    if not directory.is_dir():
        return []
    paths = sorted(directory.rglob("*.py"))
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise ValueError("Unsafe Python source path.")
    return [p.relative_to(root).as_posix() for p in paths if p.is_file()]


def select(root, changed):
    root = Path(root).resolve()
    tests = [p for p in files_under(root, TEST_ROOT) if Path(p).name.startswith("test_")]
    def fallback(reason):
        return {"mode": "full", "reason": reason, "tests": tests,
                "full_ci_required": True, "changed": changed}
    if not tests or not isinstance(changed, list) or not changed:
        return fallback("unknown_or_empty_change_set")
    sources = [p for prefix in PACKAGES for p in files_under(root, prefix)]
    modules = {module_name(p): p for p in sources}
    if len(modules) != len(sources):
        return fallback("ambiguous_module_names")
    known = set(modules)
    changed_sources, changed_tests = set(), set()
    for path in changed:
        if not isinstance(path, str) or path not in sources + tests:
            # Includes deleted/renamed files, configuration, fixtures, PHP,
            # unknown paths, and changed conftest.py; never guess coverage.
            return fallback("unmapped_change")
        if path in tests:
            changed_tests.add(path)
        else:
            changed_sources.add(module_name(path))
    graph, dynamic_modules = {}, set()
    try:
        for name, path in modules.items():
            package = name if path.endswith("/__init__.py") else name.rpartition(".")[0]
            dependencies, dynamic = imports((root / path).read_text(encoding="utf-8"), package, known)
            graph[name] = dependencies | ((parents(name) - {name}) & known)
            if dynamic:
                dynamic_modules.add(name)
        affected = set(changed_sources)
        if affected:
            affected.update(dynamic_modules)
        while True:
            expanded = affected | {m for m, dependencies in graph.items() if dependencies & affected}
            if expanded == affected:
                break
            affected = expanded
        selected = set(changed_tests)
        for path in tests:
            dependencies, dynamic = imports((root / path).read_text(encoding="utf-8"), "", known)
            if dependencies & affected or (dynamic and changed_sources):
                selected.add(path)
    except (SyntaxError, UnicodeError, OSError):
        return fallback("source_analysis_failed")
    if not selected or len(selected) == len(tests):
        return fallback("no_safe_smaller_selection")
    return {"mode": "focused", "reason": "advisory_static_import_graph",
            "changed": changed, "affected_modules": sorted(affected),
            "tests": sorted(selected), "full_ci_required": True,
            "limitation": "static imports cannot establish complete dynamic or fixture coverage"}


def git_changes(root, base):
    if not isinstance(base, str) or not re.fullmatch(r"[a-f0-9]{40}", base) or base == "0" * 40:
        return []
    try:
        raw = subprocess.check_output(["git", "diff", "--name-only", "-z", base, "HEAD"],
                                      cwd=root, stderr=subprocess.DEVNULL, timeout=30)
        return [name for name in raw.decode("utf-8").split("\0") if name]
    except (subprocess.SubprocessError, UnicodeError):
        return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--base")
    parser.add_argument("--changed", action="append")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run-focused", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    result = select(root, args.changed if args.changed is not None else git_changes(root, args.base))
    result["focused_runtime_ns"] = None
    status = 0
    if args.run_focused and result["mode"] == "focused":
        start = time.perf_counter_ns()
        run = subprocess.run([sys.executable, "-m", "pytest", "-q", *result["tests"]], cwd=root)
        status = run.returncode
        result["focused_runtime_ns"] = time.perf_counter_ns() - start
        result["focused_exit_code"] = status
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
