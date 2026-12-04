"""Portable, lossless JSON representation of a loaded course.

This is an interchange/debugging format, not a Moodle MBZ backup.
"""
from __future__ import annotations

import json
import math
from datetime import date, datetime
from pathlib import Path
from typing import Any

from .io_utils import atomic_write_text
from .models import Activity, Course


FORMAT = "magic-moodle-course-manifest"
FORMAT_VERSION = 1


def _json_value(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, Path):
        return value.as_posix()
    if isinstance(value, dict):
        result: dict[str, Any] = {}
        for key, item in value.items():
            json_key = str(key)
            if json_key in result:
                raise ValueError("Powtórzony klucz po konwersji do JSON.")
            result[json_key] = _json_value(item)
        return dict(sorted(result.items()))
    if isinstance(value, (list, tuple)):
        return [_json_value(item) for item in value]
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Manifest JSON nie może zawierać NaN ani nieskończoności.")
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    raise TypeError(f"Nieobsługiwany typ danych w manifeście: {type(value).__name__}")


def _activity_manifest(activity: Activity) -> dict[str, Any]:
    return {
        "type": activity.kind,
        "ref": activity.ref,
        "name": activity.name,
        "config": _json_value(activity.config),
        "resource": _json_value(activity.resource),
        "content": dict(sorted(activity.content.items())),
    }


def course_manifest(course: Course) -> dict[str, Any]:
    """Build a deterministic manifest without exposing absolute filesystem paths."""
    return {
        "format": FORMAT,
        "format_version": FORMAT_VERSION,
        "course": {
            "full_name": course.full_name,
            "short_name": course.short_name,
            "description": course.description,
            "metadata": _json_value(course.metadata),
        },
        "sections": [
            {
                "id": section.id,
                "name": section.name,
                "activities": [_activity_manifest(item) for item in section.activities],
            }
            for section in course.sections
        ],
        "statistics": {
            "section_count": course.section_count,
            "activity_count": course.activity_count,
            "activity_types": course.activity_types,
        },
        "compatibility": {
            "target": "intermediate representation",
            "moodle_importable": False,
            "note": "Manifest nie jest kopią zapasową Moodle (MBZ) ani plikiem importu kursu.",
        },
    }


def to_course_json(course: Course) -> str:
    """Serialize stable UTF-8 JSON: sort mapping keys, never reorder lists."""
    return json.dumps(
        course_manifest(course),
        ensure_ascii=False,
        indent=2,
        sort_keys=False,
        allow_nan=False,
    ) + "\n"


def export_course_json(course: Course, destination: str | Path) -> Path:
    """Write a course manifest, creating the destination directory if needed."""
    path = Path(destination)
    return atomic_write_text(path, to_course_json(course))
