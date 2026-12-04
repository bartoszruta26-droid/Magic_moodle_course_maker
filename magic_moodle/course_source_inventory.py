"""Inventory declared course topics and source files without writing course content."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

from .course_layout import audit_layout
from .markdown_import import MarkdownImportError, parse_outline, SOURCE_RE


def inventory(root):
    root = Path(root).resolve()
    outline = root / "course.md"
    if outline.is_symlink() or not outline.is_file():
        raise ValueError("A regular course.md is required.")
    if outline.stat().st_size > 10 * 1024 * 1024:
        raise ValueError("Outline exceeds 10 MiB.")
    result = {"course": root.name, "outline_sha256": hashlib.sha256(outline.read_bytes()).hexdigest(),
              "outline_bytes": outline.stat().st_size, "quality_reviewed": False}
    if (root / "course.yaml").is_file() and (root / "sections").is_dir():
        result.update(mode="structured", layout=audit_layout(root),
                      topic_mapping="not_applicable_to_flat_source")
        return result
    indexed = {}
    for path in sorted(root.glob("*.md")):
        match = SOURCE_RE.match(path.name)
        if not match:
            continue
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root):
            raise ValueError("Unsafe numbered source.")
        key = f"{int(match[1])}.{int(match[2])}"
        indexed.setdefault(key, []).append({"path": path.name, "bytes": path.stat().st_size})
    duplicates = sorted(key for key, files in indexed.items() if len(files) > 1)
    result["duplicate_source_ids"] = duplicates
    result["numbered_files"] = sum(len(files) for files in indexed.values())
    try:
        modules = parse_outline(outline)
    except MarkdownImportError as exc:
        result.update(mode="outline", topic_mapping="blocked", errors=[str(exc)])
        return result
    declared, present, missing, empty, unplanned = [], [], [], [], []
    for module in modules:
        if not module.topics:
            unplanned.append(module.number)
        for topic in module.topics:
            if topic.number.endswith(".0") and topic.title.startswith("Brak szczegółowego konspektu:"):
                unplanned.append(module.number)
                continue
            declared.append(topic.number)
            if topic.source is None:
                missing.append(topic.number)
            elif topic.source.stat().st_size == 0:
                empty.append(topic.number)
            else:
                present.append(topic.number)
    result.update(mode="outline", topic_mapping="inventory_only",
                  modules=len(modules), declared_topics=len(declared),
                  present_topics=len(present), present_ids=present,
                  missing_ids=missing, empty_ids=empty,
                  unplanned_modules=sorted(set(unplanned)),
                  orphan_ids=sorted(set(indexed) - set(declared)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("courses", type=Path)
    parser.add_argument("--source-sha")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.courses.resolve()
    observed = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    if args.source_sha is not None and (not re.fullmatch(r"[a-f0-9]{40}", args.source_sha) or args.source_sha != observed):
        parser.error("Source SHA differs from checkout.")
    results = []
    for course in sorted(root.iterdir()):
        if not course.is_dir() or course.is_symlink() or course.name.startswith("_") or not (course / "course.md").is_file():
            continue
        try:
            results.append(inventory(course))
        except (ValueError, OSError) as exc:
            results.append({"course": course.name, "topic_mapping": "blocked", "errors": [str(exc)]})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    report = {"source_sha": observed, "courses": results, "scope": "one_checkout_not_all_active_branches"}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"source_sha": observed, "courses": len(results)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
