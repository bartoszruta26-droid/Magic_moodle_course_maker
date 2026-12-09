"""Preflight and publish supported course content to a Moodle site."""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sqlite3
from contextlib import contextmanager, nullcontext
from pathlib import Path
from dataclasses import dataclass
from typing import Any
from urllib.parse import unquote, urlsplit

from .gift import GiftParseError, parse_gift, validate_question_bank
from .io_utils import atomic_write_text
from .models import Course
from .moodle_api import MoodleAPIError, MoodleClient


@dataclass(frozen=True)
class PublishPlan:
    course: dict[str, Any]
    activities: tuple[dict[str, Any], ...]
    warnings: tuple[str, ...]


def _book_assets_payload(activity_path: Path, html: str) -> list[dict[str, str]]:
    """Read only referenced, bounded binary assets without following symlinks."""
    if activity_path.is_symlink():
        raise MoodleAPIError("Katalog aktywności Book nie może być dowiązaniem symbolicznym.")
    chapters_root = activity_path / "chapters"
    assets_root = chapters_root / "assets"
    if not chapters_root.exists() or not assets_root.exists():
        return []
    if chapters_root.is_symlink() or assets_root.is_symlink() or not assets_root.is_dir():
        raise MoodleAPIError("Katalog zasobów Book musi być zwykłym katalogiem.")
    references = set()
    candidates = []
    for match in re.finditer(
        r"(?:src|href|poster|srcset)\s*=\s*([\"'])(.*?)\1",
        html,
        flags=re.IGNORECASE | re.DOTALL,
    ):
        candidates.extend(
            part.strip().split()[0]
            for part in match.group(2).split(",")
            if part.strip()
        )
    candidates.extend(
        match.group(1).strip().strip("\"'")
        for match in re.finditer(r"url\(\s*([^)]*?)\s*\)", html, flags=re.IGNORECASE)
    )
    for raw in candidates:
        parsed = urlsplit(raw)
        if parsed.scheme or parsed.netloc or parsed.path.startswith(("/", "#")):
            continue
        clean = unquote(parsed.path)
        if clean.startswith("assets/"):
            references.add(clean)
    files: list[dict[str, str]] = []
    total = 0
    for path in sorted(assets_root.rglob("*")):
        if path.is_symlink():
            raise MoodleAPIError("Zasoby Book nie mogą zawierać dowiązań symbolicznych.")
        if path.is_dir():
            continue
        if not path.is_file():
            raise MoodleAPIError("Zasób Book musi być zwykłym plikiem.")
        relative = path.relative_to(assets_root)
        if "assets/" + relative.as_posix() not in references:
            continue
        if any(part in {"", ".", ".."} or "\\" in part or "\x00" in part for part in relative.parts):
            raise MoodleAPIError("Niebezpieczna ścieżka zasobu Book.")
        if len(files) >= 100:
            raise MoodleAPIError("Limit 100 plików zasobów Book został przekroczony.")
        size = path.stat().st_size
        if size > 2 * 1024 * 1024:
            raise MoodleAPIError("Pojedynczy zasób Book przekracza limit 2 MiB.")
        total += size
        if total > 5 * 1024 * 1024:
            raise MoodleAPIError("Łączny rozmiar zasobów Book przekracza limit 5 MiB.")
        parent = relative.parent.as_posix()
        files.append({
            "filepath": "/assets/" if parent == "." else "/assets/" + parent + "/",
            "filename": relative.name,
            "contentbase64": base64.b64encode(path.read_bytes()).decode("ascii"),
        })
    return files


def _rewrite_book_asset_urls(html: str, files: list[dict[str, str]]) -> str:
    """Rewrite local references only when their bytes are included in this chapter."""
    known = set()
    for item in files:
        folder = item["filepath"].strip("/")
        known.add(folder + "/" + item["filename"])

    def rewrite(raw: str) -> str:
        if raw.startswith(("http://", "https://", "//", "data:", "#", "mailto:", "tel:")):
            return raw
        clean = unquote(raw.split("#", 1)[0].split("?", 1)[0])
        if clean not in known:
            return raw
        return "@@PLUGINFILE@@/" + raw

    html = re.sub(
        r"(?P<prefix>\bsrcset\s*=\s*)(?P<quote>[\"'])(?P<value>.*?)(?P=quote)",
        lambda m: m.group("prefix") + m.group("quote") + ", ".join(
            " ".join([rewrite(tokens[0])] + tokens[1:])
            for tokens in [candidate.strip().split() for candidate in m.group("value").split(",")]
            if tokens
        ) + m.group("quote"),
        html,
        flags=re.IGNORECASE,
    )
    html = re.sub(
        r"(?P<quote>[\"'])(?P<url>assets/[^\"']+)(?P=quote)",
        lambda m: m.group("quote") + rewrite(m.group("url")) + m.group("quote"),
        html,
    )
    html = re.sub(
        r"url\((?P<quote>[\"']?)(?P<url>assets/[^)\"'\s]+)(?P=quote)\)",
        lambda m: "url(" + m.group("quote") + rewrite(m.group("url")) + m.group("quote") + ")",
        html,
        flags=re.IGNORECASE,
    )
    return html


def _course_payload(course: Course, category_id: int) -> dict[str, Any]:
    config = course.metadata.get("course", {})
    if not isinstance(config, dict):
        raise MoodleAPIError("course.yaml: pole course musi być mapą.")

    if isinstance(category_id, bool) or not isinstance(category_id, (int, str)):
        raise MoodleAPIError("categoryid musi być dodatnim identyfikatorem liczbowym Moodle.")
    if isinstance(category_id, str) and not category_id.strip().isdigit():
        raise MoodleAPIError("categoryid musi być dodatnim identyfikatorem liczbowym Moodle.")
    category_id = int(category_id)
    if category_id < 1:
        raise MoodleAPIError("categoryid musi być dodatni.")

    fullname = course.full_name.strip() if isinstance(course.full_name, str) else ""
    shortname = course.short_name.strip() if isinstance(course.short_name, str) else ""
    if not fullname or len(fullname) > 255 or any(ord(char) < 32 for char in fullname):
        raise MoodleAPIError("course.full_name musi zawierać od 1 do 255 znaków bez znaków sterujących.")
    if not shortname or len(shortname) > 100 or any(ord(char) < 32 for char in shortname):
        raise MoodleAPIError("course.short_name musi zawierać od 1 do 100 znaków bez znaków sterujących.")
    if not isinstance(course.description, str) or len(course.description) > 100000:
        raise MoodleAPIError("Opis kursu musi być tekstem o długości do 100 000 znaków.")

    course_format = config.get("format", "topics")
    if not isinstance(course_format, str) or not course_format or len(course_format) > 50:
        raise MoodleAPIError("course.format musi być niepustą nazwą formatu Moodle do 50 znaków.")
    if not all(char.isalnum() or char == "_" for char in course_format) or not course_format[0].isalpha():
        raise MoodleAPIError("course.format zawiera niedozwolone znaki.")

    def binary_option(key: str, default: int) -> int:
        value = config.get(key, default)
        if isinstance(value, bool):
            return int(value)
        if isinstance(value, int) and value in {0, 1}:
            return value
        raise MoodleAPIError(f"course.{key} musi mieć wartość 0, 1 lub logiczną.")

    visible = binary_option("visible", 1)
    showgrades = binary_option("show_grades", 1)
    newsitems = config.get("news_items", 5)
    if isinstance(newsitems, bool) or not isinstance(newsitems, int) or not 0 <= newsitems <= 10:
        raise MoodleAPIError("course.news_items musi być liczbą całkowitą od 0 do 10.")

    lang = config.get("lang", "pl")
    if not isinstance(lang, str) or not lang or len(lang) > 20:
        raise MoodleAPIError("course.lang musi być kodem języka o długości 1–20 znaków.")
    if not all(char.isalnum() or char in {"_", "-"} for char in lang):
        raise MoodleAPIError("course.lang zawiera niedozwolone znaki.")

    numsections = max(course.section_count - 1, 0)
    if numsections > 52:
        raise MoodleAPIError("Kurs przekracza limit 52 sekcji tematycznych obsługiwany przez publikator.")

    payload = {
        "fullname": fullname,
        "shortname": shortname,
        "categoryid": category_id,
        "summary": _markdown_to_html(course.description),
        "summaryformat": 1,
        "format": course_format,
        "numsections": numsections,
        "visible": visible,
        "lang": lang,
        "showgrades": showgrades,
        "newsitems": newsitems,
    }
    idnumber = config.get("idnumber")
    if idnumber not in (None, ""):
        if isinstance(idnumber, bool) or not isinstance(idnumber, (str, int)):
            raise MoodleAPIError("course.idnumber musi być tekstem lub liczbą całkowitą.")
        idnumber = str(idnumber).strip()
        if len(idnumber) > 100 or any(ord(char) < 32 for char in idnumber):
            raise MoodleAPIError("course.idnumber może mieć maksymalnie 100 znaków bez znaków sterujących.")
        payload["idnumber"] = idnumber
    return payload


def _markdown_to_html(source: str) -> str:
    """Render Markdown przez wspólny, bezpieczny renderer projektu."""
    from .markdown import render_markdown

    return render_markdown(source, heading_offset=1).rstrip("\n")


def build_publish_plan(course: Course, category_id: int) -> PublishPlan:
    payload = _course_payload(course, category_id)
    activities: list[dict[str, Any]] = []
    warnings: list[str] = []
    preparation_status = course.metadata.get("metadata", {}).get("preparation_status")
    if preparation_status in {"template", "incomplete"}:
        warnings.append("Kurs jest szablonem lub nieukończonym szkicem; wymaga przeglądu przed publikacją.")
    if course.metadata.get("metadata", {}).get("source_format") == "markdown-outline":
        report_path = course.root / "import-report.json"
        try:
            if report_path.is_symlink() or report_path.stat().st_size > 10 * 1024 * 1024:
                raise ValueError("unsafe import report")
            report = json.loads(report_path.read_text(encoding="utf-8"))
            if not isinstance(report, dict) or not isinstance(report.get("missing_topics"), list):
                raise ValueError("invalid import report")
            if report["missing_topics"]:
                warnings.append(f"Import Markdown: brak {len(report['missing_topics'])} tematów; uzupełnij źródła i ponów import.")
            assets = report.get("assets", {})
            if assets.get("missing") or assets.get("rejected"):
                warnings.append("Import Markdown: nierozwiązane zasoby lokalne; sprawdź import-report.json.")
        except (OSError, ValueError, TypeError, AttributeError):
            warnings.append("Import Markdown: brak poprawnego import-report.json; nie można potwierdzić kompletności.")
    seen_idnumbers: set[str] = set()
    seen_sections: set[str] = set()
    for section_index, section in enumerate(course.sections):
        if section.id in seen_sections:
            warnings.append(f"Powtórzony identyfikator sekcji '{section.id}'.")
            continue
        seen_sections.add(section.id)
        for activity in section.activities:
            if activity.kind not in {"page", "label", "url", "book", "quiz", "assignment", "file", "glossary"}:
                warnings.append(
                    f"Sekcja {section_index}, '{activity.name}': typ '{activity.kind}' "
                    "nie jest jeszcze obsługiwany przez wbudowany adapter REST."
                )
                continue
            source_identity = f"{course.short_name}|{section.id}|{activity.kind}|{activity.ref}"
            source_idnumber = "mm-" + hashlib.sha256(source_identity.encode("utf-8")).hexdigest()[:32]
            if source_idnumber in seen_idnumbers:
                warnings.append(f"Powtórzony identyfikator aktywności '{source_idnumber}'.")
                continue
            seen_idnumbers.add(source_idnumber)
            item = {
                "sectionnum": section_index,
                "type": activity.kind,
                "name": activity.name,
                "idnumber": source_idnumber,
                "content": "" if activity.kind == "file" else _markdown_to_html("\n\n".join(activity.content.values())),
            }
            if activity.kind == "quiz":
                questions_file = activity.resource.get("questions_file", "questions.gift")
                if not isinstance(questions_file, str) or not questions_file.strip():
                    warnings.append(f"Quiz '{activity.name}': questions_file musi wskazywać plik GIFT.")
                    continue
                gift_source = activity.content.get(questions_file)
                if not isinstance(gift_source, str) or not gift_source.strip():
                    warnings.append(f"Quiz '{activity.name}': brak pliku pytań '{questions_file}'.")
                    continue
                if len(gift_source.encode("utf-8")) > 2 * 1024 * 1024:
                    warnings.append(f"Quiz '{activity.name}': plik GIFT przekracza limit 2 MiB.")
                    continue
                try:
                    bank = parse_gift(gift_source, source_name=questions_file)
                    bank_errors = validate_question_bank(bank)
                except GiftParseError as exc:
                    warnings.append(f"Quiz '{activity.name}': błąd GIFT: {exc}")
                    continue
                if bank_errors:
                    warnings.extend(f"Quiz '{activity.name}': {error}" for error in bank_errors)
                    continue
                if not bank.questions or len(bank.questions) > 250:
                    warnings.append(f"Quiz '{activity.name}' musi zawierać od 1 do 250 pytań.")
                    continue
                intro = activity.resource.get("intro", "")
                if not isinstance(intro, str) or len(intro) > 20000:
                    warnings.append(f"Quiz '{activity.name}': intro musi być tekstem do 20 000 znaków.")
                    continue
                timelimit = activity.resource.get("time_limit", 0)
                attempts = activity.resource.get("attempts", 1)
                grade = activity.resource.get("grade", 10)
                completion = activity.resource.get("completion", {})
                passingpercent = activity.resource.get("grade_passing", completion.get("min_score", 0) if isinstance(completion, dict) else 0)
                questionsperpage = activity.resource.get("questions_per_page", 1)
                shuffleanswers = activity.resource.get("shuffle_answers", True)
                if isinstance(timelimit, bool) or not isinstance(timelimit, int) or not 0 <= timelimit <= 86400:
                    warnings.append(f"Quiz '{activity.name}': time_limit musi mieścić się w zakresie 0–86400 sekund.")
                    continue
                if isinstance(attempts, bool) or not isinstance(attempts, int) or not 0 <= attempts <= 10:
                    warnings.append(f"Quiz '{activity.name}': attempts musi być liczbą całkowitą 0–10.")
                    continue
                if isinstance(grade, bool) or not isinstance(grade, (int, float)) or not 0 < grade <= 1000:
                    warnings.append(f"Quiz '{activity.name}': grade musi być większe od 0 i nie większe niż 1000.")
                    continue
                if isinstance(passingpercent, bool) or not isinstance(passingpercent, (int, float)) or not 0 <= passingpercent <= 100:
                    warnings.append(f"Quiz '{activity.name}': grade_passing musi być procentem 0–100.")
                    continue
                if isinstance(questionsperpage, bool) or not isinstance(questionsperpage, int) or not 0 <= questionsperpage <= 50:
                    warnings.append(f"Quiz '{activity.name}': questions_per_page musi być liczbą całkowitą 0–50.")
                    continue
                if not isinstance(shuffleanswers, (bool, int)) or shuffleanswers not in (0, 1, False, True):
                    warnings.append(f"Quiz '{activity.name}': shuffle_answers musi być wartością logiczną.")
                    continue
                completion = activity.resource.get("completion", {})
                if not isinstance(completion, dict):
                    warnings.append(f"Quiz '{activity.name}': completion musi być mapą.")
                    continue
                completionenabled = completion.get("enabled", False)
                completiontype = completion.get("type", "grade")
                if not isinstance(completionenabled, bool):
                    warnings.append(f"Quiz '{activity.name}': completion.enabled musi być wartością logiczną.")
                    continue
                if completiontype not in {"grade", "view"}:
                    warnings.append(f"Quiz '{activity.name}': completion.type musi mieć wartość grade lub view.")
                    continue
                if completionenabled and completiontype == "grade" and passingpercent <= 0:
                    warnings.append(f"Quiz '{activity.name}': ukończenie według oceny wymaga dodatniego grade_passing lub completion.min_score.")
                    continue
                if "grade_passing" in activity.resource and "min_score" in completion:
                    if float(activity.resource["grade_passing"]) != float(completion["min_score"]):
                        warnings.append(f"Quiz '{activity.name}': grade_passing i completion.min_score muszą być zgodne.")
                        continue
                syncfields = ["name"]
                if "intro" in activity.resource or "markdown_file" in activity.resource:
                    syncfields.append("intro")
                for sourcefield, targetfield in (
                    ("time_limit", "timelimit"),
                    ("attempts", "attempts"),
                    ("grade", "grade"),
                    ("grade_passing", "passingpercent"),
                    ("shuffle_answers", "shuffleanswers"),
                    ("questions_per_page", "questionsperpage"),
                ):
                    if sourcefield in activity.resource:
                        syncfields.append(targetfield)
                if "completion" in activity.resource:
                    syncfields.append("completion")
                    if "min_score" in completion:
                        syncfields.append("passingpercent")
                item.update({
                    "intro": _markdown_to_html(intro),
                    "gift": gift_source,
                    "giftsha256": hashlib.sha256(gift_source.encode("utf-8")).hexdigest(),
                    "timelimit": timelimit,
                    "attempts": attempts,
                    "grade": float(grade),
                    "passingpercent": float(passingpercent),
                    "shuffleanswers": bool(shuffleanswers),
                    "questionsperpage": questionsperpage,
                    "completionenabled": completionenabled,
                    "completiontype": completiontype,
                    "questioncount": len(bank.questions),
                    "questiontypes": bank.by_type(),
                    "syncfields": syncfields,
                })
            if activity.kind == "glossary":
                entries = activity.resource.get("entries", [])
                if not isinstance(entries, list) or not entries or len(entries) > 500:
                    warnings.append(f"Słownik '{activity.name}' musi zawierać od 1 do 500 haseł.")
                    continue
                planned_entries = []
                seen_terms = set()
                seen_sourceids = set()
                total_entry_bytes = 0
                entries_invalid = False
                for entry_index, entry in enumerate(entries):
                    if not isinstance(entry, dict):
                        warnings.append(f"Słownik '{activity.name}': entries[{entry_index}] musi być mapą.")
                        entries_invalid = True
                        continue
                    term = entry.get("term")
                    definition = entry.get("definition")
                    entry_format = entry.get("format", "html")
                    if (not isinstance(term, str) or not term.strip() or len(term.strip()) > 255
                            or not isinstance(definition, str) or not definition.strip()):
                        warnings.append(f"Słownik '{activity.name}': hasło {entry_index + 1} wymaga term i definition.")
                        entries_invalid = True
                        continue
                    if entry_format not in {"html", "markdown", "plain"}:
                        warnings.append(f"Słownik '{activity.name}': entries[{entry_index}].format musi być html, markdown lub plain.")
                        entries_invalid = True
                        continue
                    term_key = term.strip().casefold()
                    if term_key in seen_terms:
                        warnings.append(f"Słownik '{activity.name}': powtórzone hasło '{term.strip()}'.")
                        entries_invalid = True
                        continue
                    seen_terms.add(term_key)
                    sourceid = entry.get("source_id", entry.get("id"))
                    if sourceid is None:
                        # Backward-compatible identity: stable while the term is unchanged.
                        sourceid = "term-" + hashlib.sha256(term_key.encode("utf-8")).hexdigest()[:32]
                    if (not isinstance(sourceid, str) or not sourceid.strip()
                            or len(sourceid.strip()) > 100
                            or not all(ch.isascii() and (ch.isalnum() or ch in "._-") for ch in sourceid.strip())):
                        warnings.append(f"Słownik '{activity.name}': entries[{entry_index}].source_id musi mieć 1–100 bezpiecznych znaków.")
                        entries_invalid = True
                        continue
                    sourceid = sourceid.strip()
                    if sourceid in seen_sourceids:
                        warnings.append(f"Słownik '{activity.name}': powtórzony source_id '{sourceid}'.")
                        entries_invalid = True
                        continue
                    seen_sourceids.add(sourceid)
                    definition_html = (
                        definition if entry_format == "html"
                        else _markdown_to_html(definition)
                    )
                    total_entry_bytes += len(term.strip().encode("utf-8")) + len(definition_html.encode("utf-8"))
                    if len(definition_html) > 100000 or total_entry_bytes > 5 * 1024 * 1024:
                        warnings.append(f"Słownik '{activity.name}': treść haseł przekracza limit 5 MiB lub 100 000 znaków na definicję.")
                        entries_invalid = True
                        break
                    planned_entries.append({
                        "sourceid": sourceid,
                        "term": term.strip(),
                        "definition": definition_html,
                    })
                if entries_invalid or len(planned_entries) != len(entries):
                    continue
                intro_source = activity.resource.get("intro", "")
                if not isinstance(intro_source, str) or len(intro_source) > 20000:
                    warnings.append(f"Słownik '{activity.name}': intro musi być tekstem do 20 000 znaków.")
                    continue
                item.update({
                    "intro": _markdown_to_html(intro_source),
                    "entries": planned_entries,
                    "entrycount": len(planned_entries),
                })
            if activity.kind == "file":
                if len(activity.content) != 1:
                    warnings.append(f"Plik '{activity.name}': aktywność musi wskazywać dokładnie jeden plik.")
                    continue
                filename, encoded = next(iter(activity.content.items()))
                if (not isinstance(filename, str) or not filename.strip()
                        or filename in {".", ".."} or "/" in filename or chr(92) in filename
                        or len(filename) > 255):
                    warnings.append(f"Plik '{activity.name}': nieprawidłowa nazwa pliku.")
                    continue
                if not isinstance(encoded, str):
                    warnings.append(f"Plik '{activity.name}': zawartość pliku musi być zakodowana base64.")
                    continue
                try:
                    filebytes = base64.b64decode(encoded, validate=True)
                except (ValueError, base64.binascii.Error):
                    warnings.append(f"Plik '{activity.name}': nieprawidłowe kodowanie base64.")
                    continue
                if not filebytes or len(filebytes) > 5 * 1024 * 1024:
                    warnings.append(f"Plik '{activity.name}': rozmiar musi mieścić się w zakresie 1 B–5 MiB.")
                    continue
                intro_source = activity.resource.get("intro", "")
                if not isinstance(intro_source, str) or len(intro_source) > 20000:
                    warnings.append(f"Plik '{activity.name}': intro musi być tekstem do 20 000 znaków.")
                    continue
                item.update({
                    "filename": filename,
                    "contentbase64": encoded,
                    "intro": _markdown_to_html(intro_source),
                    "filesize": len(filebytes),
                    "syncfields": ["name", "file"] + (["intro"] if "intro" in activity.resource else []),
                })
            if activity.kind == "assignment":
                intro_source = activity.resource.get("intro", "")
                markdown_file = activity.resource.get("markdown_file")
                if markdown_file:
                    intro_source = activity.content.get(markdown_file, intro_source)
                if not isinstance(intro_source, str) or len(intro_source) > 100000:
                    warnings.append(f"Zadanie '{activity.name}': intro musi być tekstem do 100 000 znaków.")
                    continue
                submissiontype = activity.resource.get("submission_type")
                if submissiontype is None:
                    configured_types = activity.resource.get("submission_types", ["file", "onlinetext"])
                    if (not isinstance(configured_types, list) or not configured_types
                            or any(value not in {"onlinetext", "file"} for value in configured_types)):
                        warnings.append(f"Zadanie '{activity.name}': submission_types musi być niepustą listą wartości file/onlinetext.")
                        continue
                    submissiontype = "both" if set(configured_types) == {"file", "onlinetext"} else configured_types[0]
                if submissiontype not in {"onlinetext", "file", "both"}:
                    warnings.append(f"Zadanie '{activity.name}': submission_type musi mieć wartość onlinetext, file lub both.")
                    continue
                grade = activity.resource.get("grade", activity.resource.get("grademax", 100))
                maxfiles = activity.resource.get("max_files", activity.resource.get("max_attachments", 5))
                maxbytes = activity.resource.get("max_file_size", 10 * 1024 * 1024)
                if isinstance(grade, bool) or not isinstance(grade, (int, float)) or not 0 < grade <= 10000:
                    warnings.append(f"Zadanie '{activity.name}': grade musi być większe od 0 i nie większe niż 10000.")
                    continue
                if isinstance(maxfiles, bool) or not isinstance(maxfiles, int) or not 1 <= maxfiles <= 20:
                    warnings.append(f"Zadanie '{activity.name}': max_files musi mieścić się w zakresie 1–20.")
                    continue
                if isinstance(maxbytes, bool) or not isinstance(maxbytes, int) or not 1 <= maxbytes <= 100 * 1024 * 1024:
                    warnings.append(f"Zadanie '{activity.name}': max_file_size musi mieścić się w zakresie 1 B–100 MiB.")
                    continue
                date_fields = {}
                date_invalid = False
                for source_key, target_key in (
                    ("allowsubmissionsfromdate", "allowsubmissionsfromdate"),
                    ("duedate", "duedate"),
                    ("cutoffdate", "cutoffdate"),
                ):
                    value = activity.resource.get(source_key, 0)
                    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                        warnings.append(f"Zadanie '{activity.name}': {source_key} musi być nieujemnym znacznikiem czasu Unix.")
                        date_invalid = True
                        break
                    date_fields[target_key] = value
                if date_invalid:
                    continue
                start = date_fields["allowsubmissionsfromdate"]
                due = date_fields["duedate"]
                cutoff = date_fields["cutoffdate"]
                if ((start and due and due <= start) or (due and cutoff and cutoff < due)
                        or (start and cutoff and cutoff < start)):
                    warnings.append(f"Zadanie '{activity.name}': daty otwarcia, terminu i zamknięcia są w nieprawidłowej kolejności.")
                    continue
                completion = activity.resource.get("completion", {})
                if not isinstance(completion, dict):
                    warnings.append(f"Zadanie '{activity.name}': completion musi być mapą.")
                    continue
                completionenabled = completion.get("enabled", False)
                if not isinstance(completionenabled, bool):
                    warnings.append(f"Zadanie '{activity.name}': completion.enabled musi być wartością logiczną.")
                    continue
                submissiondrafts = activity.resource.get("submission_drafts", False)
                requiresstatement = activity.resource.get("require_submission_statement", False)
                if not isinstance(submissiondrafts, bool) or not isinstance(requiresstatement, bool):
                    warnings.append(f"Zadanie '{activity.name}': submission_drafts i require_submission_statement muszą być wartościami logicznymi.")
                    continue
                syncfields = ["name"]
                if "intro" in activity.resource or markdown_file:
                    syncfields.append("intro")
                for datefield in ("allowsubmissionsfromdate", "duedate", "cutoffdate"):
                    if datefield in activity.resource:
                        syncfields.append(datefield)
                if "grade" in activity.resource or "grademax" in activity.resource:
                    syncfields.append("grade")
                if "submission_type" in activity.resource or "submission_types" in activity.resource:
                    syncfields.append("submissiontype")
                if "max_files" in activity.resource or "max_attachments" in activity.resource:
                    syncfields.append("maxfiles")
                if "max_file_size" in activity.resource:
                    syncfields.append("maxbytes")
                if "submission_drafts" in activity.resource:
                    syncfields.append("submissiondrafts")
                if "require_submission_statement" in activity.resource:
                    syncfields.append("requiresubmissionstatement")
                if "completion" in activity.resource and "enabled" in completion:
                    syncfields.append("completionenabled")
                item.update({
                    "intro": _markdown_to_html(intro_source),
                    "submissiontype": submissiontype,
                    "grade": float(grade),
                    "maxfiles": maxfiles,
                    "maxbytes": maxbytes,
                    "submissiondrafts": submissiondrafts,
                    "requiresubmissionstatement": requiresstatement,
                    "completionenabled": completionenabled,
                    "syncfields": syncfields,
                    **date_fields,
                })
            if activity.kind == "book":
                chapters = activity.resource.get("chapters", [])
                if not isinstance(chapters, list) or not chapters or len(chapters) > 200:
                    warnings.append(f"Książka '{activity.name}' musi zawierać od 1 do 200 rozdziałów.")
                    continue
                planned_chapters = []
                seen_chapter_sourceids = set()
                total_chapter_bytes = 0
                total_asset_bytes = 0
                for chapter_index, chapter in enumerate(chapters):
                    if not isinstance(chapter, dict):
                        warnings.append(f"Książka '{activity.name}': chapters[{chapter_index}] musi być mapą.")
                        continue
                    title = chapter.get("title")
                    if not isinstance(title, str) or not title.strip() or len(title.strip()) > 255:
                        warnings.append(f"Książka '{activity.name}': rozdział {chapter_index + 1} ma nieprawidłowy tytuł.")
                        continue
                    content_file = chapter.get("content_file")
                    if content_file:
                        chapter_source = activity.content.get(content_file)
                        if chapter_source is None:
                            warnings.append(f"Książka '{activity.name}': brak pliku rozdziału '{content_file}'.")
                            continue
                    else:
                        chapter_source = chapter.get("content", "")
                    if not isinstance(chapter_source, str):
                        warnings.append(f"Książka '{activity.name}': treść rozdziału '{title}' musi być tekstem.")
                        continue
                    subchapter_value = chapter.get("subchapter", False)
                    if not isinstance(subchapter_value, bool):
                        warnings.append(
                            f"Książka '{activity.name}': chapters[{chapter_index}].subchapter musi być wartością logiczną."
                        )
                        continue
                    subchapter = subchapter_value
                    chapter_sourceid = chapter.get("source_id", chapter.get("id"))
                    if chapter_sourceid is None:
                        chapter_sourceid = "title-" + hashlib.sha256(title.strip().casefold().encode("utf-8")).hexdigest()[:32]
                    if (not isinstance(chapter_sourceid, str) or not chapter_sourceid.strip()
                            or len(chapter_sourceid.strip()) > 100
                            or not all(ch.isascii() and (ch.isalnum() or ch in "._-") for ch in chapter_sourceid.strip())):
                        warnings.append(f"Książka '{activity.name}': chapters[{chapter_index}].source_id musi mieć 1–100 bezpiecznych znaków ASCII.")
                        continue
                    chapter_sourceid = chapter_sourceid.strip()
                    if chapter_sourceid in seen_chapter_sourceids:
                        warnings.append(f"Książka '{activity.name}': powtórzony source_id rozdziału '{chapter_sourceid}'.")
                        continue
                    seen_chapter_sourceids.add(chapter_sourceid)
                    chapter_html = _markdown_to_html(chapter_source)
                    total_chapter_bytes += len(chapter_html.encode("utf-8"))
                    if total_chapter_bytes > 5 * 1024 * 1024:
                        warnings.append(
                            f"Książka '{activity.name}': łączny rozmiar treści rozdziałów przekracza limit 5 MiB."
                        )
                        break
                    if chapter_index == 0 and subchapter:
                        warnings.append(f"Książka '{activity.name}': pierwszy rozdział nie może być podrozdziałem.")
                        continue
                    try:
                        chapter_files = _book_assets_payload(section.path / activity.ref, chapter_html)
                        asset_bytes = sum(len(base64.b64decode(item["contentbase64"])) for item in chapter_files)
                        total_asset_bytes += asset_bytes
                        if total_chapter_bytes + total_asset_bytes > 5 * 1024 * 1024:
                            raise MoodleAPIError("Łączny rozmiar treści i zasobów Book przekracza limit 5 MiB.")
                        chapter_html = _rewrite_book_asset_urls(chapter_html, chapter_files)
                    except (OSError, ValueError, KeyError) as exc:
                        warnings.append(f"Książka '{activity.name}': błąd zasobów: {exc}")
                        continue
                    planned_chapters.append({
                        "sourceid": chapter_sourceid,
                        "title": title.strip(),
                        "content": chapter_html,
                        "subchapter": subchapter,
                        "files": chapter_files,
                    })
                numbering = activity.resource.get("numbering", 1)
                if isinstance(numbering, bool) or not isinstance(numbering, int) or numbering not in {0, 1, 2, 3}:
                    warnings.append(f"Książka '{activity.name}': numbering musi mieć wartość 0, 1, 2 lub 3.")
                    continue
                if len(planned_chapters) != len(chapters):
                    continue
                item["chapters"] = planned_chapters
                item["numbering"] = numbering
            if activity.kind == "url":
                target_url = (
                    activity.resource.get("externalurl")
                    or activity.resource.get("url")
                    or activity.config.get("externalurl")
                    or activity.config.get("url")
                )
                if not isinstance(target_url, str) or not target_url.strip():
                    warnings.append(
                        f"Aktywność URL '{activity.name}' nie zawiera pola externalurl/url."
                    )
                    continue
                normalized_url = target_url.strip()
                try:
                    parsed_url = urlsplit(normalized_url)
                    valid_url = (
                        parsed_url.scheme.lower() in {"http", "https"}
                        and bool(parsed_url.hostname)
                        and not any(character.isspace() for character in normalized_url)
                    )
                    if parsed_url.port is not None:
                        valid_url = valid_url and 1 <= parsed_url.port <= 65535
                except ValueError:
                    valid_url = False
                if not valid_url:
                    warnings.append(
                        f"Aktywność URL '{activity.name}' ma nieprawidłowy adres: "
                        "wymagany jest bezwzględny adres HTTP lub HTTPS."
                    )
                    continue
                item["externalurl"] = normalized_url
            activities.append(item)
    return PublishPlan(payload, tuple(activities), tuple(warnings))


def _publish_plan_identity_fingerprint(plan: PublishPlan, course: Course) -> str:
    """Fingerprint stable course/activity identities, excluding editable content."""
    identity = {
        "course_shortname": course.short_name,
        "sections": [section.id for section in course.sections],
        "activities": [
            {
                "idnumber": activity["idnumber"],
                "type": activity["type"],
                "sectionnum": activity["sectionnum"],
            }
            for activity in plan.activities
        ],
    }
    try:
        encoded = json.dumps(identity, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise MoodleAPIError("Nie można utworzyć skrótu tożsamości publikacji.") from exc
    return hashlib.sha256(encoded).hexdigest()


def _publish_plan_fingerprint(plan: PublishPlan, course: Course) -> str:
    try:
        encoded = json.dumps(
            {"course": plan.course, "activities": plan.activities,
             "sections": [{"id": section.id, "name": section.name} for section in course.sections]},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise MoodleAPIError("Nie można utworzyć skrótu planu publikacji.") from exc
    return hashlib.sha256(encoded).hexdigest()


def _write_publish_state(path: Path, state: dict[str, Any]) -> None:
    try:
        content = json.dumps(state, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if len(content.encode("utf-8")) > 1024 * 1024:
            raise ValueError("Manifest przekracza limit 1 MiB.")
        atomic_write_text(path, content, sync_directory=True)
    except (OSError, TypeError, ValueError) as exc:
        raise MoodleAPIError(f"Nie można bezpiecznie zapisać manifestu publikacji: {exc}") from exc


@contextmanager
def _publish_state_lock(path: Path):
    """Serialize cooperating publishers sharing a manifest on a local filesystem.

    The SQLite transaction is only a lock, not a transaction on Moodle.
    Distinct manifests, hosts or non-cooperating writers are not covered.
    """
    if path.is_symlink():
        raise MoodleAPIError("Plik manifestu publikacji nie może być dowiązaniem symbolicznym.")
    path.parent.mkdir(parents=True, exist_ok=True)
    canonical = path.resolve()
    database = canonical.with_name(canonical.name + ".lock.sqlite3")
    if database.is_symlink() or (database.exists() and not database.is_file()):
        raise MoodleAPIError("Nieprawidłowy plik blokady publikacji.")
    try:
        connection = sqlite3.connect(database, timeout=0, isolation_level=None)
    except sqlite3.Error as exc:
        raise MoodleAPIError("Nie można otworzyć blokady manifestu publikacji.") from exc
    try:
        try:
            connection.execute("BEGIN IMMEDIATE")
        except sqlite3.Error as exc:
            raise MoodleAPIError("Manifest publikacji jest zajęty lub blokada jest niedostępna.") from exc
        yield
    finally:
        connection.close()


def _load_or_create_publish_state(
    path: Path, plan: PublishPlan, site: dict[str, Any], course: Course
) -> dict[str, Any]:
    if path.is_symlink():
        raise MoodleAPIError("Plik manifestu publikacji nie może być dowiązaniem symbolicznym.")
    site_root = site.get("siteurl") or site.get("wwwroot")
    if not isinstance(site_root, str) or not site_root.strip():
        raise MoodleAPIError("Moodle nie zwrócił wwwroot; nie można bezpiecznie powiązać manifestu z witryną.")
    site_fingerprint = hashlib.sha256(site_root.rstrip("/").encode("utf-8")).hexdigest()
    plan_fingerprint = _publish_plan_fingerprint(plan, course)
    if path.exists():
        try:
            if path.stat().st_size > 1024 * 1024:
                raise MoodleAPIError("Manifest publikacji przekracza limit 1 MiB.")
            state = json.loads(path.read_text(encoding="utf-8"))
        except MoodleAPIError:
            raise
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise MoodleAPIError("Istniejący manifest publikacji jest uszkodzony lub nieczytelny.") from exc
        if not isinstance(state, dict):
            raise MoodleAPIError("Manifest publikacji ma niepoprawny format.")
        identity_fingerprint = _publish_plan_identity_fingerprint(plan, course)
        if (
            state.get("format") != "magic-moodle-publish-state"
            or type(state.get("version")) is not int
            or state.get("version") not in {1, 2, 3}
            or state.get("course_shortname") != course.short_name
            or state.get("moodle_site_sha256") != site_fingerprint
            or (state.get("version") in {2, 3} and state.get("identity_sha256") != identity_fingerprint)
            or (state.get("version") == 1 and state.get("plan_sha256") != plan_fingerprint)
        ):
            raise MoodleAPIError(
                "Manifest publikacji dotyczy innego kursu, planu lub serwera Moodle. "
                "Wybierz nowy plik stanu albo świadomie usuń poprzedni."
            )
        course_id = state.get("course_id")
        if course_id is not None and (
            isinstance(course_id, bool) or not isinstance(course_id, int) or course_id < 1
        ):
            raise MoodleAPIError("Manifest publikacji zawiera nieprawidłowy identyfikator kursu.")
        if not isinstance(state.get("sections_completed"), list) or not isinstance(
            state.get("activities_completed"), dict
        ):
            raise MoodleAPIError("Manifest publikacji zawiera nieprawidłowy zapis postępu.")
        if state["version"] < 3:
            # Old manifests never recorded intent before a remote mutation.
            if state.get("status") != "complete" or state.get("pending_operation") is not None:
                raise MoodleAPIError("Starszy nieukończony manifest wymaga uzgodnienia z Moodle przed ponowieniem.")
            state["version"] = 3
            state["identity_sha256"] = identity_fingerprint
            state["pending_operation"] = None
        if "pending_operation" not in state:
            raise MoodleAPIError("Manifest v3 nie zawiera dziennika operacji.")
        if state["pending_operation"] is not None:
            raise MoodleAPIError("Nieznany skutek poprzedniej operacji; wymagane uzgodnienie z Moodle przed ponowieniem.")
        if state.get("status") not in {"started", "in_progress", "complete"}:
            raise MoodleAPIError("Manifest publikacji wymaga uzgodnienia stanu.")
        return state

    state = {
        "format": "magic-moodle-publish-state",
        "version": 3,
        "pending_operation": None,
        "identity_sha256": _publish_plan_identity_fingerprint(plan, course),
        "course_shortname": course.short_name,
        "plan_sha256": plan_fingerprint,
        "moodle_site_sha256": site_fingerprint,
        "status": "started",
        "course_id": None,
        "course_created": None,
        "sections_completed": [],
        "activities_completed": {},
        "failed_step": None,
        "failed_activity_idnumber": None,
        "last_error_type": None,
    }
    _write_publish_state(path, state)
    return state


def _record_publish_intent(path, state, step, *, activity_id=None):
    if state is None:
        return
    if state.get("pending_operation") is not None:
        raise MoodleAPIError("Nierozstrzygnięta operacja publikacji.")
    state["pending_operation"] = {
        "step": step,
        "course_id": state.get("course_id"),
        "activity_idnumber": activity_id,
        "plan_sha256": state["plan_sha256"],
    }
    state["status"] = "in_progress"
    _write_publish_state(path, state)


def _positive_id(value):
    return type(value) is int and value > 0


def _validate_activity_receipt(activity, result):
    expected_type = {"file": "resource", "assignment": "assign"}.get(
        activity["type"], activity["type"])
    if (not isinstance(result, dict)
            or not _positive_id(result.get("cmid"))
            or not _positive_id(result.get("instanceid"))
            or result.get("modname") != expected_type
            or type(result.get("created")) is not bool
            or type(result.get("updated")) is not bool
            or (result["created"] and result["updated"])):
        raise MoodleAPIError("Nieprawidłowe potwierdzenie zapisu aktywności Moodle.")


def publish_course(
    client: MoodleClient,
    course: Course,
    category_id: int,
    *,
    dry_run: bool = False,
    state_file: str | Path | None = None,
) -> dict[str, Any]:
    """Publish a course and optionally persist a secret-free, resumable progress manifest.

    Completed steps are replayed only when no unresolved intent remains.
    An interrupted mutation with unknown outcome blocks automatic retries.
    """
    plan = build_publish_plan(course, category_id)
    if plan.warnings:
        raise MoodleAPIError(
            "Publikacja zatrzymana przed zmianami: " + " ".join(plan.warnings)
        )
    if dry_run:
        return {
            "dry_run": True,
            "course": plan.course,
            "activity_count": len(plan.activities),
            "activities": list(plan.activities),
        }
    if any(activity["type"] in {"glossary", "book", "file", "quiz"} for activity in plan.activities) and state_file is None:
        raise MoodleAPIError(
            "Synchronizacja Book, Glossary, Resource i Quiz wymaga --state-file, aby zachować mapowania "
            "elementów podrzędnych oraz skróty treści zarządzanych przez publikator."
        )

    site = client.site_info()
    functions = {
        item.get("name")
        for item in site.get("functions", [])
        if isinstance(item, dict)
    }
    required = {
        "core_course_get_courses_by_field",
        "core_course_create_courses",
        "local_magicmoodle_update_section",
    }
    for activity in plan.activities:
        if activity["type"] in {"page", "label", "url"}:
            required.add("local_magicmoodle_create_activity")
        elif activity["type"] == "book":
            required.add("local_magicmoodle_create_book")
        elif activity["type"] == "quiz":
            required.add("local_magicmoodle_create_quiz")
        elif activity["type"] == "assignment":
            required.add("local_magicmoodle_create_assignment")
        elif activity["type"] == "file":
            required.add("local_magicmoodle_create_resource")
        elif activity["type"] == "glossary":
            required.add("local_magicmoodle_create_glossary")
    missing = sorted(required - functions)
    if missing:
        raise MoodleAPIError(
            "Token nie udostępnia wymaganych funkcji: " + ", ".join(missing)
            + ". Sprawdź konfigurację usługi zewnętrznej Moodle."
        )

    state_path = Path(state_file).expanduser() if state_file is not None else None
    with _publish_state_lock(state_path) if state_path is not None else nullcontext():
        state = (
            _load_or_create_publish_state(state_path, plan, site, course)
            if state_path is not None else None
        )

        try:
            if state is not None and state.get("course_id") is not None:
                remote_course = client.get_course_by_shortname(plan.course["shortname"])
                if (not isinstance(remote_course, dict) or not _positive_id(remote_course.get("id"))
                        or remote_course["id"] != state["course_id"]):
                    raise MoodleAPIError(
                        "Kurs zapisany w manifeście nie istnieje już pod oczekiwaną nazwą skróconą. "
                        "Nie utworzono nowego kursu automatycznie."
                    )
                created = False
            else:
                _record_publish_intent(state_path, state, "ensure_course")
                remote_course, created = client.ensure_course(plan.course)
            if (not isinstance(remote_course, dict) or not _positive_id(remote_course.get("id"))
                    or remote_course.get("shortname") != plan.course["shortname"]
                    or type(created) is not bool):
                raise MoodleAPIError("Nieprawidłowe potwierdzenie tożsamości kursu Moodle.")
            course_id = remote_course["id"]
            if state is not None:
                state["course_id"] = course_id
                state["course_created"] = bool(created)
                # Content may change between runs; identity remains bound to this course/site.
                state["plan_sha256"] = _publish_plan_fingerprint(plan, course)
                state["identity_sha256"] = _publish_plan_identity_fingerprint(plan, course)
                state["status"] = "in_progress"
                state["pending_operation"] = None
                state["failed_step"] = None
                state["last_error_type"] = None
                _write_publish_state(state_path, state)

            section_results = []
            for index, section in enumerate(course.sections):
                _record_publish_intent(state_path, state, f"section:{index}")
                try:
                    result = client.update_section(course_id, index, section.name)
                    if (not isinstance(result, dict)
                            or not _positive_id(result.get("courseid"))
                            or result["courseid"] != course_id
                            or type(result.get("sectionnum")) is not int
                            or result["sectionnum"] != index
                            or type(result.get("updated")) is not bool):
                        raise MoodleAPIError("Nieprawidłowe potwierdzenie zapisu sekcji Moodle.")
                except Exception as exc:
                    if state is not None:
                        state["status"] = "partial"
                        state["failed_step"] = f"section:{index}"
                        state["last_error_type"] = type(exc).__name__
                        try:
                            _write_publish_state(state_path, state)
                        except MoodleAPIError:
                            pass
                    raise MoodleAPIError(
                        f"Publikacja przerwana podczas aktualizacji sekcji {index} ('{section.name}'). "
                        f"Kurs '{course.short_name}' został już utworzony lub odnaleziony. "
                        f"Przed ponowieniem uzgodnij wynik operacji w Moodle. Szczegóły: {exc}"
                    ) from exc
                section_results.append(result)
                if state is not None:
                    if index not in state["sections_completed"]:
                        state["sections_completed"].append(index)
                    state["pending_operation"] = None
                    state["failed_step"] = None
                    state["last_error_type"] = None
                    _write_publish_state(state_path, state)

            activity_results = []
            for position, activity in enumerate(plan.activities, start=1):
                _record_publish_intent(state_path, state, f"activity:{position}",
                                       activity_id=activity["idnumber"])
                try:
                    if activity["type"] == "book":
                        book_activity = dict(activity)
                        if state is not None:
                            previous = state["activities_completed"].get(activity["idnumber"], {})
                            book_activity["chapterids"] = previous.get("chapterids", [])
                        result = client.create_book(course_id, activity["sectionnum"], book_activity)
                    elif activity["type"] == "quiz":
                        quiz_activity = dict(activity)
                        if state is not None:
                            previous = state["activities_completed"].get(activity["idnumber"], {})
                            quiz_activity["previousgiftsha256"] = previous.get("giftsha256", "")
                        result = client.create_quiz(course_id, activity["sectionnum"], quiz_activity)
                    elif activity["type"] == "assignment":
                        result = client.create_assignment(course_id, activity["sectionnum"], activity)
                    elif activity["type"] == "file":
                        resource_activity = dict(activity)
                        if state is not None:
                            previous = state["activities_completed"].get(activity["idnumber"], {})
                            resource_activity["previousfilename"] = previous.get("filename", "")
                            resource_activity["previoussha256"] = previous.get("sha256", "")
                        result = client.create_resource(course_id, activity["sectionnum"], resource_activity)
                    elif activity["type"] == "glossary":
                        glossary_activity = dict(activity)
                        if state is not None:
                            previous = state["activities_completed"].get(activity["idnumber"], {})
                            glossary_activity["entryids"] = previous.get("entryids", [])
                        result = client.create_glossary(course_id, activity["sectionnum"], glossary_activity)
                    else:
                        result = client.create_activity(course_id, activity["sectionnum"], activity)
                    _validate_activity_receipt(activity, result)
                except Exception as exc:
                    if state is not None:
                        state["status"] = "partial"
                        state["failed_step"] = f"activity:{position}"
                        state["failed_activity_idnumber"] = activity["idnumber"]
                        state["last_error_type"] = type(exc).__name__
                        try:
                            _write_publish_state(state_path, state)
                        except MoodleAPIError:
                            pass
                    raise MoodleAPIError(
                        f"Publikacja przerwana na aktywności {position}/{len(plan.activities)}: "
                        f"'{activity['name']}' (typ {activity['type']}, idnumber {activity['idnumber']}). "
                        f"Poprzednio obsłużono {len(activity_results)} aktywności. "
                        "Przed ponowieniem sprawdź rzeczywisty wynik operacji w Moodle; "
                        "brak potwierdzenia nie oznacza braku zapisu. "
                        f"Szczegóły: {exc}"
                    ) from exc
                activity_results.append(result)
                if state is not None:
                    state["activities_completed"][activity["idnumber"]] = {
                        "type": activity["type"],
                        "name": activity["name"],
                        "cmid": result.get("cmid") if isinstance(result, dict) else None,
                        "instanceid": result.get("instanceid") if isinstance(result, dict) else None,
                        "created": result.get("created") if isinstance(result, dict) else None,
                        **({"entryids": result.get("entryids", [])} if activity["type"] == "glossary" and isinstance(result, dict) else {}),
                        **({"chapterids": result.get("chapterids", [])} if activity["type"] == "book" and isinstance(result, dict) else {}),
                        **({"filename": result.get("filename"), "sha256": result.get("sha256")} if activity["type"] == "file" and isinstance(result, dict) else {}),
                        **({"giftsha256": result.get("giftsha256")} if activity["type"] == "quiz" and isinstance(result, dict) else {}),
                    }
                    state["pending_operation"] = None
                    state["failed_step"] = None
                    state["failed_activity_idnumber"] = None
                    state["last_error_type"] = None
                    _write_publish_state(state_path, state)

            if state is not None:
                state["status"] = "complete"
                state["failed_step"] = None
                state["failed_activity_idnumber"] = None
                state["last_error_type"] = None
                _write_publish_state(state_path, state)
            return {
                "dry_run": False,
                "course": remote_course,
                "course_created": created,
                "sections_updated": len(section_results),
                # Keep the legacy key for callers; the new keys make synchronization outcomes explicit.
                "activities_created": activity_results,
                "activities_processed": activity_results,
                "activities_updated": [
                    item for item in activity_results
                    if isinstance(item, dict) and item.get("updated") is True
                ],
                "state_file": str(state_path) if state_path is not None else None,
            }
        except MoodleAPIError:
            raise
        except Exception as exc:
            if state is not None:
                state["status"] = "partial"
                state["last_error_type"] = type(exc).__name__
                try:
                    _write_publish_state(state_path, state)
                except MoodleAPIError:
                    pass
            raise MoodleAPIError(f"Nieoczekiwany błąd publikacji Moodle: {type(exc).__name__}") from exc
