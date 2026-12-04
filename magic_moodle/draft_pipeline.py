"""Prepare an isolated Moodle draft; never contact a Moodle server."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import tempfile
from pathlib import Path

import yaml

from .course_export import export_course_json
from .gift import parse_gift, validate_question_bank
from .io_utils import atomic_write_text
from .loader import load_course
from .markdown_import import import_markdown_course
from .moodle_publish import build_publish_plan
from .moodle_xml import export_moodle_xml
from .validation import validate_course


def prepare_draft(source: Path, destination: Path, *, short_name: str,
                  category_id: int, source_sha: str, gift: Path | None = None,
                  resource: Path | None = None,
                  module_numbers: tuple[int, ...] | None = None) -> dict:
    """Stage outputs together; failed preparation never publishes a partial directory."""
    if not re.fullmatch(r"[a-f0-9]{40}", source_sha):
        raise ValueError("A full lowercase source commit SHA is required.")
    source = source.resolve(strict=True)
    destination = destination.resolve()
    if destination.exists() or destination.is_relative_to(source.parent):
        raise ValueError("Destination must be new and outside the source directory.")
    if not short_name.startswith("MM-PILOT-"):
        raise ValueError("Draft shortname must begin MM-PILOT-.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".mm-draft-", dir=destination.parent))
    try:
        root = stage / "course"
        imported = import_markdown_course(source, root, short_name=short_name,
                                          module_numbers=module_numbers)
        sections = sorted((root / "sections").iterdir())
        if not sections:
            raise ValueError("No sections available.")
        if len(sections) > 52:
            raise ValueError("Choose at most 52 modules using repeated --module options.")
        # Keep Moodle's general section distinct from teaching modules.
        general = root / "sections" / "00-general"
        general.mkdir()
        (general / "section.yaml").write_text(
            yaml.safe_dump({"id": 0, "name": "Ogólne", "modules": []}, allow_unicode=True),
            encoding="utf-8")
        section = sections[0]
        section_file = section / "section.yaml"
        config = yaml.safe_load(section_file.read_text(encoding="utf-8"))
        if resource is not None:
            resource = resource.resolve(strict=True)
            if not resource.is_file() or not 1 <= resource.stat().st_size <= 5 * 1024 * 1024:
                raise ValueError("Resource must be a regular file of 1 B–5 MiB.")
            ref = "pilot-files/" + resource.name
            (section / "pilot-files").mkdir()
            shutil.copyfile(resource, section / ref)
            config["modules"].append({"type": "file", "ref": ref, "name": "Materiał kontrolny"})
        if gift is not None:
            gift = gift.resolve(strict=True)
            if not gift.is_file() or gift.stat().st_size > 2 * 1024 * 1024:
                raise ValueError("GIFT must be a regular file of at most 2 MiB.")
            text = gift.read_text(encoding="utf-8")
            bank = parse_gift(text)
            errors = validate_question_bank(bank)
            # The pilot uses additive multi-choice grading, not alternative partially correct single answers.
            for question in bank.questions:
                if question.qtype == "multichoice":
                    positive = sum(answer.fraction for answer in question.answers if answer.fraction > 0)
                    if not math.isclose(positive, 100.0, abs_tol=0.01):
                        errors.append(f"{question.name}: positive answer fractions must sum to 100 for the pilot.")
            if errors or not 1 <= len(bank.questions) <= 250:
                raise ValueError("GIFT validation failed: " + "; ".join(errors))
            quiz = section / "quiz-pilot"
            quiz.mkdir()
            (quiz / "questions.gift").write_text(text, encoding="utf-8")
            (quiz / "quiz.yaml").write_text(yaml.safe_dump({
                "questions_file": "questions.gift", "grade": 10,
                "grade_passing": 60, "attempts": 2,
            }), encoding="utf-8")
            config["modules"].append({"type": "quiz", "ref": quiz.name, "name": "Quiz kontrolny"})
            export_moodle_xml(bank, stage / "questions.xml")
        section_file.write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
        imported["destination"] = str(destination / "course")
        atomic_write_text(root / "import-report.json", json.dumps(imported, ensure_ascii=False, indent=2))
        course = load_course(root)
        validation = validate_course(course)
        plan = build_publish_plan(course, category_id)
        if plan.course["visible"] != 0:
            raise ValueError("Draft is not hidden.")
        export_course_json(course, stage / "course.json")
        atomic_write_text(stage / "publish-plan.json", json.dumps({
            "course": plan.course, "activities": plan.activities, "warnings": plan.warnings,
        }, ensure_ascii=False, indent=2))
        errors = [item.message for item in validation.errors] + list(plan.warnings)
        report = {"source_sha": source_sha, "status": "blocked" if errors else "prepared",
                  "visible": 0, "activity_types": course.activity_types,
                  "scope": imported["scope"], "selected_modules": imported["selected_modules"],
                  "omitted_modules": imported["omitted_modules"],
                  "errors": errors, "mbz_status": "not_generated", "remote_writes": 0,
                  "artifacts": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in stage.iterdir() if p.is_file()}}
        atomic_write_text(stage / "draft-report.json", json.dumps(report, ensure_ascii=False, indent=2))
        if destination.exists():
            raise ValueError("Destination appeared during preparation.")
        os.rename(stage, destination)
        return report
    finally:
        if stage.exists():
            shutil.rmtree(stage)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--short-name", required=True)
    parser.add_argument("--category-id", type=int, required=True)
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--gift", type=Path)
    parser.add_argument("--resource", type=Path)
    parser.add_argument("--module", type=int, action="append", help="Repeat to select explicit modules.")
    args = parser.parse_args()
    report = prepare_draft(args.source, args.destination, short_name=args.short_name,
                           category_id=args.category_id, source_sha=args.source_sha,
                           gift=args.gift, resource=args.resource,
                           module_numbers=tuple(args.module) if args.module else None)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 2 if report["status"] == "blocked" else 0


if __name__ == "__main__":
    raise SystemExit(main())
