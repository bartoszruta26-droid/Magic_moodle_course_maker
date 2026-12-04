"""Audit source and generated Moodle course directories without modifying them."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .loader import CourseLoadError, load_course
from .validation import validate_course

def audit_layout(root: Path) -> dict:
    root = root.resolve()
    config = root / "course.yaml"
    sections = sorted((root / "sections").glob("*/section.yaml"))
    result = {"course": root.name, "config_present": config.is_file(),
              "config_nonempty": config.is_file() and config.stat().st_size > 0,
              "sections": len(sections), "empty_section_configs": sum(p.stat().st_size == 0 for p in sections),
              "missing_preparation_dirs": [d for d in ("sections", "question-bank", "media") if not (root / d).is_dir()],
              "errors": []}
    if not result["config_nonempty"]:
        result["status"] = "source-only" if (root / "course.md").is_file() and not config.exists() else "incomplete"
        return result
    try:
        course = load_course(root)
        report = validate_course(course)
        result["errors"] = [f.message for f in report.errors]
        result["warnings"] = [f.message for f in report.warnings]
        result["activities"] = course.activity_count
        status = course.metadata.get("metadata", {}).get("preparation_status")
        result["status"] = ("incomplete" if result["errors"] or result["empty_section_configs"] or not course.sections
                            else status if status in {"template", "incomplete"} else "structured")
    except (CourseLoadError, OSError, ValueError) as exc:
        result["status"] = "incomplete"
        result["errors"] = [str(exc)]
    return result

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("courses", type=Path)
    args = parser.parse_args()
    roots = [p for p in sorted(args.courses.iterdir()) if p.is_dir() and not p.name.startswith("_")
             and ((p / "course.md").is_file() or (p / "course.yaml").is_file())]
    print(json.dumps([audit_layout(p) for p in roots], ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
