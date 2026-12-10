"""Walidacja niezależna od specyficznych wymagań pojedynczego kursu."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .activity_content import activity_map_issue, single_source_content_issue
from .activity_intro import valid_assignment_intro, valid_short_intro
from .activity_urls import resolve_activity_url
from .book_options import MAX_BOOK_CHAPTERS, is_book_numbering, normalized_book_source_id
from .gift import LEGACY_MED10_COURSE
from .glossary_options import glossary_issue
from .manifest_values import manifest_json_value, manifest_text_is_utf8
from .models import Activity, Course, Section
from .quiz_options import EMPTY, INVALID, quiz_bank_issue
from .section_order import inconsistent_section_order
from .visibility import has_invalid_explicit_visibility, valid_visibility_flag


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    path: str
    message: str


@dataclass
class ValidationReport:
    findings: list[Finding] = field(default_factory=list)

    @property
    def errors(self) -> list[Finding]:
        return [item for item in self.findings if item.severity == "error"]

    @property
    def warnings(self) -> list[Finding]:
        return [item for item in self.findings if item.severity == "warning"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def add(self, severity: str, code: str, path: Path | str, message: str) -> None:
        self.findings.append(Finding(severity, code, str(path), message))


def validate_course(course: Course) -> ValidationReport:
    report = ValidationReport()
    root = course.root.resolve()

    if not (root / "course.yaml").is_file():
        report.add("error", "COURSE_CONFIG_MISSING", root, "Brak course.yaml.")

    for field in ("full_name", "short_name"):
        value = getattr(course, field)
        if not isinstance(value, str) or not value.strip():
            report.add("error", "COURSE_NAME_INVALID", root / "course.yaml",
                       f"Pole {field} kursu musi być niepustym tekstem.")
        elif not manifest_text_is_utf8(value):
            report.add("error", "COURSE_TEXT_ENCODING_INVALID", root / "course.yaml",
                       f"Pole {field} kursu musi dać się zapisać jako UTF-8.")

    if not isinstance(course.description, str):
        report.add("error", "COURSE_DESCRIPTION_INVALID", root / "course.yaml",
                   "Opis kursu musi być tekstem.")
    elif not manifest_text_is_utf8(course.description):
        report.add("error", "COURSE_TEXT_ENCODING_INVALID", root / "course.yaml",
                   "Pole description kursu musi dać się zapisać jako UTF-8.")

    metadata = course.metadata
    if not isinstance(metadata, dict):
        report.add("error", "COURSE_METADATA_INVALID", root / "course.yaml",
                   "Metadane kursu muszą być obiektem.")
        metadata = {}
    else:
        try:
            manifest_json_value(metadata)
        except (TypeError, ValueError) as error:
            report.add("error", "COURSE_METADATA_JSON_INVALID", root / "course.yaml",
                       f"Metadane nie nadają się do eksportu JSON: {error}")
    if "course" in metadata and not isinstance(metadata["course"], dict):
        report.add("error", "COURSE_METADATA_CONFIG_INVALID", root / "course.yaml",
                   "Pole course w metadanych musi być obiektem.")

    if has_invalid_explicit_visibility(metadata.get("course")):
        report.add("error", "COURSE_VISIBILITY_INVALID", root / "course.yaml",
                   "Pole visible kursu musi mieć wartość 0, 1 albo logiczną.")

    if not isinstance(course.sections, (list, tuple)):
        report.add("error", "COURSE_SECTIONS_INVALID", root / "course.yaml",
                   "Kurs musi zawierać listę sekcji.")
        return report

    if all(isinstance(section, Section) for section in course.sections):
        invalid_order = inconsistent_section_order(metadata, [section.id for section in course.sections])
        if invalid_order is not None:
            report.add("error", "COURSE_SECTION_ORDER_INVALID", root / "course.yaml",
                       f"Pole {invalid_order} musi odpowiadać kolejności sekcji eksportu.")

    if not course.sections:
        report.add("warning", "NO_SECTIONS", root, "Kurs nie zawiera wykrytych sekcji.")

    seen_ids: set[str] = set()
    for index, section in enumerate(course.sections):
        if not isinstance(section, Section):
            report.add("error", "SECTION_INVALID", root / "course.yaml",
                       f"Pozycja nr {index + 1} musi być sekcją.")
            continue
        section_root = section.path.resolve()
        if not section_root.is_relative_to(root):
            report.add("error", "SECTION_OUTSIDE_COURSE", section.path,
                       "Katalog sekcji wychodzi poza katalog kursu.")
            continue
        config = section_root / "section.yaml"
        if section.summary_markdown is not None and not isinstance(section.summary_markdown, str):
            report.add("error", "SECTION_SUMMARY_INVALID", section_root / "section.md",
                       "Wczytane podsumowanie sekcji musi być tekstem.")
        elif section.summary_markdown is not None and not manifest_text_is_utf8(section.summary_markdown):
            report.add("error", "SECTION_TEXT_ENCODING_INVALID", section_root / "section.md",
                       "Pole summary_markdown sekcji musi dać się zapisać jako UTF-8.")
        if section.visible is not None and not valid_visibility_flag(section.visible, allow_boolean=False):
            report.add("error", "SECTION_VISIBILITY_INVALID", config,
                       "Znormalizowane pole visible sekcji musi mieć wartość 0 albo 1.")
        if not isinstance(section.id, str) or not section.id.strip():
            report.add("error", "SECTION_ID_INVALID", config,
                       "Identyfikator sekcji musi być niepustym tekstem.")
        elif not manifest_text_is_utf8(section.id):
            report.add("error", "SECTION_ID_ENCODING_INVALID", config,
                       "Identyfikator sekcji (id) musi dać się zapisać jako UTF-8.")
            continue
        elif section.id in seen_ids:
            report.add("error", "DUPLICATE_SECTION_ID", config,
                       f"Powtórzony identyfikator sekcji: {section.id}.")
        else:
            seen_ids.add(section.id)
        if not isinstance(section.name, str) or not section.name.strip():
            report.add("error", "SECTION_NAME_INVALID", config,
                       "Nazwa sekcji musi być niepustym tekstem.")
        elif not manifest_text_is_utf8(section.name):
            report.add("error", "SECTION_TEXT_ENCODING_INVALID", config,
                       "Pole name sekcji musi dać się zapisać jako UTF-8.")

        summary = section.path / "section.md"
        if not summary.is_file():
            report.add("warning", "SECTION_SUMMARY_MISSING", section.path,
                       "Brak opcjonalnego pliku section.md.")

        if not isinstance(section.activities, (list, tuple)):
            report.add("error", "SECTION_ACTIVITIES_INVALID", config,
                       "Sekcja musi zawierać listę aktywności.")
            continue

        seen_activity_keys: set[tuple[str, str]] = set()
        for activity in section.activities:
            if not isinstance(activity, Activity) or any(
                not isinstance(value, str) or not value.strip()
                for value in (activity.kind, activity.ref)
            ):
                report.add("error", "ACTIVITY_IDENTITY_INVALID", config,
                           "Typ i odwołanie aktywności muszą być niepustym tekstem.")
                continue
            invalid_identity_fields = [field for field in ("kind", "ref")
                                       if not manifest_text_is_utf8(getattr(activity, field))]
            if invalid_identity_fields:
                for field in invalid_identity_fields:
                    report.add("error", "ACTIVITY_IDENTITY_ENCODING_INVALID", config,
                               f"Pole {field} aktywności musi dać się zapisać jako UTF-8.")
                continue
            key = (activity.kind, activity.ref)
            if key in seen_activity_keys:
                report.add("error", "DUPLICATE_ACTIVITY_IDENTITY", config,
                           f"Powtórzona aktywność w sekcji {section.id!r}: {activity.kind!r}, {activity.ref!r}.")
            seen_activity_keys.add(key)
            if not isinstance(activity.name, str) or not activity.name.strip():
                report.add("error", "ACTIVITY_NAME_INVALID", config,
                           f"Nazwa aktywności {activity.ref!r} musi być niepustym tekstem.")
            elif not manifest_text_is_utf8(activity.name):
                report.add("error", "ACTIVITY_TEXT_ENCODING_INVALID", config,
                           "Pole name aktywności musi dać się zapisać jako UTF-8.")
            map_issue = activity_map_issue(activity)
            if map_issue is not None:
                code, message = map_issue
                report.add("error", code, config, f"Aktywność {activity.ref!r}: {message}")
                continue
            manifest_invalid = False
            for field in ("config", "resource"):
                try:
                    manifest_json_value(getattr(activity, field))
                except (TypeError, ValueError) as error:
                    manifest_invalid = True
                    report.add("error", "ACTIVITY_MANIFEST_JSON_INVALID", config,
                               f"Aktywność {activity.ref!r}, pole {field}: {error}")
            if manifest_invalid:
                continue
            if has_invalid_explicit_visibility(activity.config):
                report.add("error", "ACTIVITY_VISIBILITY_INVALID", config,
                           f"Pole visible aktywności {activity.ref!r} musi mieć wartość 0, 1 albo logiczną.")
            target = (section_root / activity.ref).resolve()
            if not target.exists():
                report.add("error", "ACTIVITY_REF_MISSING", config,
                           f"Aktywność '{activity.name}' wskazuje nieistniejący zasób: {activity.ref}.")
                continue
            if not target.is_relative_to(section_root):
                report.add("error", "ACTIVITY_REF_OUTSIDE_SECTION", config,
                           f"Odwołanie '{activity.ref}' wychodzi poza katalog sekcji.")
                continue

            if activity.kind in {"quiz", "file", "glossary"} and not valid_short_intro(
                activity.resource.get("intro", "")
            ):
                report.add("error", "ACTIVITY_SHORT_INTRO_INVALID", target,
                           "Pole intro musi być tekstem do 20 000 znaków.")

            issue = single_source_content_issue(activity.kind, activity.content)
            if issue is not None:
                message = {
                    "SINGLE_SOURCE_CONTENT_MISSING": "Nie wczytano jedynego źródła treści aktywności.",
                    "SINGLE_SOURCE_CONTENT_MULTIPLE": "Aktywność musi wskazywać dokładnie jedno źródło treści.",
                    "FILE_CONTENT_BASE64_INVALID": "Załącznik ma nieprawidłowe kodowanie base64.",
                }[issue]
                report.add("error", issue, target, message)

            if activity.kind == "book":
                if not activity.resource:
                    report.add("warning", "BOOK_CONFIG_MISSING", target,
                               "Nie wczytano konfiguracji book.yaml.")
                if not is_book_numbering(activity.resource.get("numbering", 1)):
                    report.add("error", "BOOK_NUMBERING_INVALID", target,
                               "Opcja numbering musi mieć wartość 0, 1, 2 lub 3.")
                chapters = activity.resource.get("chapters", [])
                if not isinstance(chapters, list) or not 1 <= len(chapters) <= MAX_BOOK_CHAPTERS:
                    report.add("error", "BOOK_CHAPTER_COUNT_INVALID", target,
                               f"Książka musi zawierać od 1 do {MAX_BOOK_CHAPTERS} rozdziałów.")
                    continue
                chapter_source_ids: set[str] = set()
                for index, chapter in enumerate(chapters):
                    chapter_file = chapter.get("content_file") if isinstance(chapter, dict) else None
                    if isinstance(chapter, dict):
                        subchapter = chapter.get("subchapter", False)
                        if not isinstance(subchapter, bool):
                            report.add("error", "BOOK_SUBCHAPTER_INVALID", target,
                                       f"Opcja subchapter rozdziału nr {index + 1} musi być wartością logiczną.")
                        elif index == 0 and subchapter:
                            report.add("error", "BOOK_FIRST_CHAPTER_NESTED", target,
                                       "Pierwszy rozdział nie może być podrozdziałem.")
                        title = chapter.get("title")
                        if not isinstance(title, str) or not title.strip() or len(title.strip()) > 255:
                            report.add("error", "BOOK_CHAPTER_TITLE_INVALID", target,
                                       f"Niepoprawny tytuł rozdziału nr {index + 1}; limit to 255 znaków.")
                        explicit_id = chapter.get("source_id", chapter.get("id"))
                        if explicit_id is not None:
                            key = normalized_book_source_id(explicit_id)
                            if key is None:
                                report.add("error", "BOOK_CHAPTER_SOURCE_ID_INVALID", target,
                                           f"Niepoprawny source_id rozdziału nr {index + 1}; oczekiwano 1–100 znaków ASCII identyfikatora.")
                            elif key in chapter_source_ids:
                                report.add("error", "BOOK_CHAPTER_SOURCE_ID_DUPLICATE", target,
                                           f"Powtórzony source_id rozdziału nr {index + 1}: {key!r}.")
                            else:
                                chapter_source_ids.add(key)
                    if isinstance(chapter, dict) and "content_file" not in chapter:
                        # Match export: an explicit inline string, even empty,
                        # is distinct from an absent or mistyped text source.
                        has_content = isinstance(chapter.get("content"), str)
                    else:
                        has_content = (isinstance(chapter_file, str) and bool(chapter_file.strip())
                                       and chapter_file in activity.content)
                    if not has_content:
                        report.add("error", "BOOK_CHAPTER_CONTENT_MISSING", target,
                                   f"Brak treści rozdziału nr {index + 1} ({chapter_file!r}).")

            elif activity.kind == "assignment":
                if not activity.resource:
                    report.add("warning", "ASSIGNMENT_CONFIG_MISSING", target,
                               "Nie wczytano konfiguracji assignment.yaml.")
                intro = activity.resource.get("intro", "")
                if "markdown_file" in activity.resource:
                    ref = activity.resource["markdown_file"]
                    if not isinstance(ref, str) or not ref.strip():
                        report.add("error", "ASSIGNMENT_INSTRUCTIONS_REF_INVALID", target,
                                   "Pole markdown_file musi być niepustym tekstem.")
                        continue
                    if ref not in activity.content:
                        report.add("error", "ASSIGNMENT_INSTRUCTIONS_MISSING", target,
                                   f"Nie wczytano zadeklarowanego pliku instrukcji {ref!r}.")
                        continue
                    intro = activity.content[ref]
                if not valid_assignment_intro(intro):
                    report.add("error", "ASSIGNMENT_INTRO_INVALID", target,
                               "Instrukcja zadania musi być tekstem do 100 000 znaków.")

            elif activity.kind == "glossary":
                issue = glossary_issue(activity.resource.get("entries"))
                if issue is not None:
                    code, message = issue
                    report.add("error", code, target, f"Słownik {activity.ref!r}: {message}")

            elif activity.kind == "url":
                _, issue = resolve_activity_url(activity.resource, activity.config)
                if issue == "URL_ADDRESS_MISSING":
                    report.add("error", issue, target, "Odnośnik nie zawiera pola externalurl/url.")
                elif issue is not None:
                    report.add("error", issue, target,
                               "Odnośnik musi być bezwzględnym adresem HTTP lub HTTPS.")

            elif activity.kind == "quiz":
                if not activity.resource:
                    report.add("warning", "QUIZ_CONFIG_MISSING", target,
                               "Nie wczytano konfiguracji quiz.yaml.")
                questions_file = activity.resource.get("questions_file")
                if (not isinstance(questions_file, str) or not questions_file.strip()
                        or questions_file not in activity.content):
                    report.add("error", "QUIZ_QUESTIONS_MISSING", target,
                               "Brak pliku pytań wskazanego przez questions_file.")
                else:
                    issue = quiz_bank_issue(activity.content[questions_file], source_name=questions_file,
                                            legacy_med10=course.root.name == LEGACY_MED10_COURSE)
                    if issue == EMPTY:
                        report.add("error", issue, target, f"Pusty plik pytań {questions_file!r}.")
                    elif issue == INVALID:
                        report.add("error", issue, target, f"Błąd składni pliku GIFT {questions_file!r}.")

    # Sprawdź składnię wszystkich plików YAML w kursie, z pominięciem kopii zapasowych.
    for path in root.rglob("*"):
        if path.is_symlink():
            if not path.resolve().is_relative_to(root):
                report.add("error", "SYMLINK_OUTSIDE_COURSE", path,
                           "Dowiązanie symboliczne wychodzi poza katalog kursu.")
                continue
            path = path.resolve()
        if not path.is_file() or path.suffix.lower() not in {".yaml", ".yml"}:
            continue
        if any(part.endswith((".bak", ".bak-v1", ".bak-gen")) for part in path.parts):
            continue
        try:
            if path.stat().st_size > 2 * 1024 * 1024:
                report.add("error", "YAML_TOO_LARGE", path,
                           "Plik YAML przekracza limit 2 MiB.")
                continue
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, yaml.YAMLError) as exc:
            report.add("error", "YAML_INVALID", path, str(exc))

    return report
