"""Portable, lossless JSON representation of a loaded course.

This is an interchange/debugging format, not a Moodle MBZ backup.
"""
from __future__ import annotations

import hashlib
import json
import math
import stat
from datetime import date, datetime
from pathlib import Path
from typing import Any

from .activity_intro import valid_assignment_intro, valid_short_intro
from .activity_urls import normalize_activity_url
from .book_options import MAX_BOOK_CHAPTERS, is_book_numbering
from .gift import GiftParseError, LEGACY_MED10_COURSE, parse_gift
from .io_utils import atomic_write_text
from .models import Activity, Course, Section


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


def _require_export_content(activity: Activity, *, legacy_med10: bool) -> None:
    """Refuse partial snapshots of learning material."""
    short_intro_kinds = {"quiz": "Quiz", "file": "Plik", "glossary": "Słownik"}
    if activity.kind in short_intro_kinds and not valid_short_intro(activity.resource.get("intro", "")):
        label = short_intro_kinds[activity.kind]
        raise ValueError(f"{label} {activity.ref!r}: intro musi być tekstem do 20 000 znaków.")
    if activity.kind == "book":
        numbering = activity.resource.get("numbering", 1)
        if not is_book_numbering(numbering):
            raise ValueError(f"Książka {activity.ref!r}: numbering musi mieć wartość 0, 1, 2 lub 3.")
        chapters = activity.resource.get("chapters")
        if not isinstance(chapters, list) or not chapters:
            raise ValueError(f"Książka {activity.ref!r}: brak listy rozdziałów do eksportu.")
        if len(chapters) > MAX_BOOK_CHAPTERS:
            raise ValueError(f"Książka {activity.ref!r} musi zawierać od 1 do {MAX_BOOK_CHAPTERS} rozdziałów.")
        chapter_source_ids: set[str] = set()
        for index, chapter in enumerate(chapters, start=1):
            missing = f"Książka {activity.ref!r}: brak treści rozdziału nr {index}."
            if not isinstance(chapter, dict):
                raise ValueError(missing)
            if "content_file" in chapter:
                ref = chapter["content_file"]
                if not isinstance(ref, str) or not ref.strip() or ref not in activity.content:
                    raise ValueError(missing)
            # Explicit inline text, including an empty string, belongs to resource metadata.
            elif not isinstance(chapter.get("content"), str):
                raise ValueError(missing)

            title = chapter.get("title")
            if not isinstance(title, str) or not title.strip() or len(title.strip()) > 255:
                raise ValueError(f"Książka {activity.ref!r}: nieprawidłowy tytuł rozdziału nr {index}.")
            subchapter = chapter.get("subchapter", False)
            if not isinstance(subchapter, bool):
                raise ValueError(
                    f"Książka {activity.ref!r}: subchapter rozdziału nr {index} musi być wartością logiczną."
                )
            if index == 1 and subchapter:
                raise ValueError(f"Książka {activity.ref!r}: pierwszy rozdział nie może być podrozdziałem.")
            # Apply the same alias precedence as the publish planner without
            # rewriting either field or inventing explicit IDs from titles.
            explicit_id = chapter.get("source_id", chapter.get("id"))
            if explicit_id is not None:
                source_key = explicit_id.strip() if isinstance(explicit_id, str) else ""
                if (not 1 <= len(source_key) <= 100
                        or not all(ch.isascii() and (ch.isalnum() or ch in "._-") for ch in source_key)):
                    raise ValueError(
                        f"Książka {activity.ref!r}: source_id rozdziału nr {index} musi mieć 1–100 "
                        "znaków ASCII (litery, cyfry, kropki, myślniki lub podkreślenia)."
                    )
                if source_key in chapter_source_ids:
                    raise ValueError(f"Książka {activity.ref!r}: powtórzony source_id rozdziału {source_key!r}.")
                chapter_source_ids.add(source_key)
    elif activity.kind == "quiz":
        ref = activity.resource.get("questions_file")
        if not isinstance(ref, str) or not ref.strip():
            raise ValueError(
                f"Quiz {activity.ref!r}: brak pliku pytań; pole questions_file musi być niepustym tekstem."
            )
        if ref not in activity.content:
            raise ValueError(f"Quiz {activity.ref!r}: brak pliku pytań; nie wczytano {ref!r}.")
        source = activity.content[ref]
        empty_bank = f"Quiz {activity.ref!r}: pusty plik pytań {ref!r}."
        # Detect a placeholder without normalizing the content stored in the manifest.
        if not isinstance(source, str) or not source.lstrip("\ufeff").strip():
            raise ValueError(empty_bank)
        # The publish planner consumes GIFT from questions_file regardless
        # of its suffix. Apply the same format check even to legacy names.
        if not any(
            line and not line.startswith(("//", "$CATEGORY:"))
            for line in (line.strip() for line in source.lstrip("\ufeff").splitlines())
        ):
            raise ValueError(empty_bank)
        try:
            # Parse only for verification. The JSON retains source line endings,
            # comments and exact text; scoring and publish limits are separate.
            bank = parse_gift(source.lstrip("\ufeff"), source_name=ref, legacy_med10=legacy_med10)
        except GiftParseError as exc:
            raise ValueError(f"Quiz {activity.ref!r}: błąd składni pliku GIFT {ref!r}.") from exc
        if not bank.questions:
            raise ValueError(empty_bank)
    elif activity.kind == "assignment":
        intro = activity.resource.get("intro", "")
        if "markdown_file" in activity.resource:
            ref = activity.resource["markdown_file"]
            if not isinstance(ref, str) or not ref.strip():
                raise ValueError(
                    f"Zadanie {activity.ref!r}: pole markdown_file musi być niepustym tekstem."
                )
            if ref not in activity.content:
                raise ValueError(
                    f"Zadanie {activity.ref!r}: brak zadeklarowanego pliku instrukcji; nie wczytano {ref!r}."
                )
            intro = activity.content[ref]
        if not valid_assignment_intro(intro):
            raise ValueError(f"Zadanie {activity.ref!r}: intro musi być tekstem do 100 000 znaków.")
    elif activity.kind == "glossary":
        entries = activity.resource.get("entries")
        if not isinstance(entries, list) or not entries:
            raise ValueError(f"Słownik {activity.ref!r}: brak listy haseł.")
        # Match the publish planner. Never truncate a dictionary to fit.
        if len(entries) > 500:
            raise ValueError(f"Słownik {activity.ref!r}: przekroczono limit 500 haseł.")
        seen_terms: set[str] = set()
        seen_source_ids: set[str] = set()
        for index, entry in enumerate(entries, start=1):
            if not isinstance(entry, dict) or any(
                not isinstance(entry.get(key), str) or not entry[key].strip()
                for key in ("term", "definition")
            ):
                raise ValueError(f"Słownik {activity.ref!r}: niepełne hasło nr {index}.")
            if len(entry["term"].strip()) > 255:
                raise ValueError(f"Słownik {activity.ref!r}: nazwa hasła nr {index} przekracza 255 znaków.")
            entry_format = entry.get("format", "html")
            if not isinstance(entry_format, str) or entry_format not in ("html", "markdown", "plain"):
                raise ValueError(
                    f"Słownik {activity.ref!r}: format hasła nr {index} musi być html, markdown lub plain."
                )
            # Verify the same identity as the publish planner, but preserve
            # original terms and identifier fields in the portable manifest.
            term_key = entry["term"].strip().casefold()
            if term_key in seen_terms:
                raise ValueError(f"Słownik {activity.ref!r}: powtórzone hasło nr {index}.")
            seen_terms.add(term_key)
            explicit_id = entry.get("source_id", entry.get("id"))
            if explicit_id is None:
                source_key = "term-" + hashlib.sha256(term_key.encode("utf-8")).hexdigest()[:32]
            else:
                source_key = explicit_id.strip() if isinstance(explicit_id, str) else ""
                if (not 1 <= len(source_key) <= 100
                        or not all(ch.isascii() and (ch.isalnum() or ch in "._-") for ch in source_key)):
                    raise ValueError(
                        f"Słownik {activity.ref!r}: source_id hasła nr {index} musi mieć 1–100 "
                        "znaków ASCII (litery, cyfry, kropki, myślniki lub podkreślenia)."
                    )
            if source_key in seen_source_ids:
                raise ValueError(f"Słownik {activity.ref!r}: powtórzony source_id hasła nr {index}.")
            seen_source_ids.add(source_key)
    elif activity.kind == "url":
        url = (activity.resource.get("externalurl") or activity.resource.get("url")
               or activity.config.get("externalurl") or activity.config.get("url"))
        if not isinstance(url, str) or not url.strip():
            raise ValueError(f"Odnośnik {activity.ref!r}: brak adresu.")
        if normalize_activity_url(url) is None:
            raise ValueError(
                f"Odnośnik {activity.ref!r}: wymagany jest bezwzględny adres HTTP lub HTTPS."
            )
    elif activity.kind in {"page", "label"}:
        if not activity.content:
            raise ValueError(f"Aktywność {activity.ref!r}: brak treści strony lub etykiety.")
        if len(activity.content) != 1:
            raise ValueError(f"Aktywność {activity.ref!r}: strona lub etykieta musi mieć dokładnie jeden plik treści.")
    elif activity.kind == "file":
        if not activity.content:
            raise ValueError(f"Zasób {activity.ref!r}: brak zawartości załącznika.")
        if len(activity.content) != 1:
            raise ValueError(f"Zasób {activity.ref!r}: aktywność musi wskazywać dokładnie jeden plik.")


def _normalize_explicit_visibility(mapping: Any, context: str) -> None:
    """Normalize the known flag on a copy already converted to JSON data."""
    if isinstance(mapping, dict) and "visible" in mapping:
        visible = mapping["visible"]
        if type(visible) not in (int, bool) or visible not in (0, 1):
            raise ValueError(f"{context}: pole 'visible' musi mieć wartość 0, 1 albo logiczną.")
        mapping["visible"] = int(visible)


def _activity_manifest(activity: Activity, *, legacy_med10: bool) -> dict[str, Any]:
    for field in ("config", "resource"):
        if not isinstance(getattr(activity, field), dict):
            raise ValueError(f"Aktywność {activity.ref!r}: pole {field!r} musi być obiektem.")
    if not isinstance(activity.content, dict) or any(
        not isinstance(ref, str) or not ref.strip() or not isinstance(text, str)
        for ref, text in activity.content.items()
    ):
        raise ValueError(f"Aktywność {activity.ref!r}: nazwy źródeł i ich treść muszą być tekstem; nazwy nie mogą być puste.")
    _require_export_content(activity, legacy_med10=legacy_med10)
    config = _json_value(activity.config)
    _normalize_explicit_visibility(config, f"Aktywność {activity.ref!r}")
    return {
        "type": activity.kind,
        "ref": activity.ref,
        "name": activity.name,
        "config": config,
        "resource": _json_value(activity.resource),
        "content": dict(sorted(activity.content.items())),
    }


def course_manifest(course: Course) -> dict[str, Any]:
    """Build a deterministic manifest without exposing absolute filesystem paths."""
    for field in ("full_name", "short_name"):
        value = getattr(course, field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"course.{field} musi być niepustym tekstem.")
    if not isinstance(course.description, str):
        raise ValueError("course.description musi być tekstem.")
    if not isinstance(course.sections, (list, tuple)):
        raise ValueError("course.sections musi być listą sekcji.")
    section_ids: set[str] = set()
    for section_index, section in enumerate(course.sections):
        if not isinstance(section, Section):
            raise ValueError(f"course.sections[{section_index}] musi być sekcją.")
        if not isinstance(section.id, str) or not section.id.strip():
            raise ValueError("Identyfikator sekcji musi być niepustym tekstem.")
        if section.id in section_ids:
            raise ValueError(f"Powtórzony identyfikator sekcji: {section.id!r}.")
        section_ids.add(section.id)
        if not isinstance(section.name, str) or not section.name.strip():
            raise ValueError(f"Sekcja {section.id!r}: pole 'name' musi być niepustym tekstem.")
        if not isinstance(section.activities, (list, tuple)):
            raise ValueError(f"Sekcja {section.id!r}: pole 'activities' musi być listą aktywności.")
        activity_keys: set[tuple[str, str]] = set()
        for activity_index, activity in enumerate(section.activities):
            if not isinstance(activity, Activity):
                raise ValueError(f"Sekcja {section.id!r}: activities[{activity_index}] musi być aktywnością.")
            if any(not isinstance(value, str) or not value.strip()
                   for value in (activity.kind, activity.ref)):
                raise ValueError(f"Sekcja {section.id!r}: typ i odwołanie aktywności muszą być niepustym tekstem.")
            key = (activity.kind, activity.ref)
            if key in activity_keys:
                raise ValueError(
                    f"Powtórzona aktywność w sekcji {section.id!r}: {activity.kind!r}, {activity.ref!r}."
                )
            activity_keys.add(key)
            if not isinstance(activity.name, str) or not activity.name.strip():
                raise ValueError(
                    f"Aktywność {activity.ref!r} w sekcji {section.id!r}: pole 'name' musi być niepustym tekstem."
                )
        if section.summary_markdown is not None and not isinstance(section.summary_markdown, str):
            raise ValueError(f"Sekcja {section.id!r}: pole 'summary_markdown' musi być tekstem.")
        visible = section.visible
        if visible is not None and (type(visible) is not int or visible not in (0, 1)):
            raise ValueError(f"Sekcja {section.id!r}: pole 'visible' musi mieć wartość 0 albo 1.")
    if not isinstance(course.metadata, dict):
        raise ValueError("course.metadata musi być obiektem.")
    if "course" in course.metadata and not isinstance(course.metadata["course"], dict):
        raise ValueError("course.metadata.course musi być obiektem.")
    if "source_section_order" in course.metadata:
        order = course.metadata["source_section_order"]
        if not isinstance(order, list) or order != [section.id for section in course.sections]:
            raise ValueError(
                "course.metadata.source_section_order musi być zgodna z kolejnością sekcji w eksporcie."
            )
    metadata = _json_value(course.metadata)
    legacy_med10 = course.root.name == LEGACY_MED10_COURSE
    _normalize_explicit_visibility(metadata.get("course"), f"Kurs {course.short_name!r}")
    return {
        "format": FORMAT,
        "format_version": FORMAT_VERSION,
        "course": {
            "full_name": course.full_name,
            "short_name": course.short_name,
            "description": course.description,
            "metadata": metadata,
        },
        "sections": [
            {
                "id": section.id,
                "name": section.name,
                **({"visible": section.visible} if section.visible is not None else {}),
                **({"summary_markdown": section.summary_markdown} if section.summary_markdown is not None else {}),
                "activities": [_activity_manifest(item, legacy_med10=legacy_med10) for item in section.activities],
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


def _matches_existing_export(path: Path, expected: bytes) -> bool:
    """Compare only an ordinary file and only up to the expected byte length."""
    try:
        initial = path.lstat()
        if not stat.S_ISREG(initial.st_mode) or initial.st_size != len(expected):
            return False
        with path.open("rb") as stream:
            actual = stream.read(len(expected) + 1)
        # A read may update atime; use identity, metadata affecting bytes and ctime.
        current = path.lstat()
        return actual == expected and (
            current.st_dev, current.st_ino, current.st_mode, current.st_size,
            current.st_mtime_ns, current.st_ctime_ns,
        ) == (
            initial.st_dev, initial.st_ino, initial.st_mode, initial.st_size,
            initial.st_mtime_ns, initial.st_ctime_ns,
        )
    except OSError:
        return False


def export_course_json(course: Course, destination: str | Path) -> Path:
    """Write or replace a manifest; leave a byte-identical ordinary file alone."""
    path = Path(destination)
    content = to_course_json(course)
    if _matches_existing_export(path, content.encode("utf-8")):
        return path
    return atomic_write_text(path, content)
