"""Import konspektu Markdown do jawnego modelu katalogowego kursu."""
from __future__ import annotations

import json
import os
import re
import shutil
import unicodedata
from dataclasses import dataclass
from pathlib import Path

import yaml


MODULE_RE = re.compile(r"^##\s+Moduł\s+(\d+)\.\s*(.+?)\s*$", re.IGNORECASE)
TOPIC_RE = re.compile(r"^###\s+(\d+)\.(\d+)\.\s*(.+?)\s*$")
SOURCE_RE = re.compile(r"^(\d+)_(\d+)_.*\.md$", re.IGNORECASE)
MAX_SOURCE_BYTES = 10 * 1024 * 1024
CATECHESIS_CHAPTER_RE = re.compile(r"^###\s+Rozdział\s+(\d+)\.\s*(.+?)\s*$", re.I)
CATECHESIS_TOPIC_RE = re.compile(r"^####\s+(\d+)\.(\d+)\.\s*(.+?)\s*$")
NAT_MODULE_RE = re.compile(r"^[-*]\s+\*\*Moduł\s+(\d+):\*\*\s*(.+?)\s*$", re.I)
NAT_DETAIL_RE = re.compile(r"^##\s+Moduł\s+(\d+)\s+[—–-]\s+szczegółowy spis treści", re.I)
NAT_TOPIC_RE = re.compile(r"^[-*]\s+\*\*(\d+)\.(\d+)\.\*\*\s*(.+?)\s*$")


class MarkdownImportError(ValueError):
    """Błąd wejściowego konspektu lub bezpiecznego importu."""


@dataclass(frozen=True)
class Topic:
    module_number: int
    number: str
    title: str
    source: Path | None


@dataclass(frozen=True)
class Module:
    number: int
    title: str
    topics: tuple[Topic, ...]


def _slug(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_value).strip("-") or "kurs"


def _read_source(path: Path) -> str:
    try:
        if path.stat().st_size > MAX_SOURCE_BYTES:
            raise MarkdownImportError(f"Plik {path.name} przekracza limit 10 MiB.")
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise MarkdownImportError(f"Nie można odczytać {path}: {exc}") from exc


def _parse_catechesis(outline: str) -> list[dict]:
    """Map chapter numbering independently of teaching module numbering."""
    modules: list[dict] = []
    current = None
    chapter = None
    for line in outline.splitlines():
        line = line.strip()
        module = MODULE_RE.match(line)
        if module:
            current = {"number": int(module[1]), "title": module[2], "topics": []}
            modules.append(current)
            chapter = None
            continue
        if line.startswith("## "):
            current = None
            chapter = None
            continue
        match = CATECHESIS_CHAPTER_RE.match(line)
        if match and current is not None:
            chapter = int(match[1])
            current["topics"].append({"number": f"{chapter}.0", "title": match[2]})
            continue
        topic = CATECHESIS_TOPIC_RE.match(line)
        if topic:
            if current is None or chapter != int(topic[1]) or int(topic[2]) == 0:
                raise MarkdownImportError(f"Nieprawidłowa hierarchia katechezy: {line}")
            current["topics"].append({"number": f"{chapter}.{int(topic[2])}", "title": topic[3]})
    return modules


def _parse_naturopathy(outline: str) -> list[dict]:
    """Represent every declared module; undeveloped outlines remain explicit gaps."""
    modules: dict[int, dict] = {}
    detail = None
    for line in outline.splitlines():
        line = line.strip()
        match = NAT_MODULE_RE.match(line)
        if match:
            number = int(match[1])
            if number in modules:
                raise MarkdownImportError(f"Powtórzony moduł naturopatii: {number}")
            modules[number] = {"number": number, "title": match[2], "topics": []}
            continue
        match = NAT_DETAIL_RE.match(line)
        if match:
            detail = int(match[1])
            if detail not in modules:
                raise MarkdownImportError(f"Nieznany moduł szczegółowy: {detail}")
            continue
        if line.startswith("## "):
            detail = None
        match = NAT_TOPIC_RE.match(line)
        if match and detail is not None:
            if int(match[1]) != detail or int(match[2]) == 0:
                raise MarkdownImportError(f"Nieprawidłowa hierarchia naturopatii: {line}")
            title = re.sub(r"\\[([^\\]]+)\\]\\([^)]*\\)", r"\\1", match[3]).split(" — ", 1)[0].strip()
            modules[detail]["topics"].append({"number": f"{detail}.{int(match[2])}", "title": title})
    for module in modules.values():
        if not module["topics"]:
            module["topics"].append({"number": f"{module['number']}.0",
                                     "title": "Brak szczegółowego konspektu: " + module["title"],
                                     "unplanned": True})
    return list(modules.values())


def parse_outline(source: Path) -> tuple[Module, ...]:
    """Odczytuje wyłącznie jawne nagłówki modułów i tematów z course.md."""
    outline = _read_source(source)
    modules: list[dict] = []
    current_module: dict | None = None
    if any(CATECHESIS_CHAPTER_RE.match(line.strip()) for line in outline.splitlines()):
        modules = _parse_catechesis(outline)
    elif any(NAT_MODULE_RE.match(line.strip()) for line in outline.splitlines()):
        modules = _parse_naturopathy(outline)

    for line in (() if modules else outline.splitlines()):
        module_match = MODULE_RE.match(line.strip())
        if module_match:
            current_module = {
                "number": int(module_match.group(1)),
                "title": module_match.group(2).strip(),
                "topics": [],
            }
            modules.append(current_module)
            continue

        topic_match = TOPIC_RE.match(line.strip())
        if topic_match and current_module is not None:
            module_number = int(topic_match.group(1))
            if module_number != current_module["number"]:
                raise MarkdownImportError(
                    f"Temat {topic_match.group(1)}.{topic_match.group(2)} "
                    f"znajduje się pod modułem {current_module['number']}."
                )
            current_module["topics"].append({
                "number": f"{module_number}.{int(topic_match.group(2))}",
                "title": topic_match.group(3).strip(),
            })

    if not modules:
        raise MarkdownImportError("Nie znaleziono nagłówków '## Moduł N.' w konspekcie.")
    if not any(module["topics"] for module in modules):
        raise MarkdownImportError("Konspekt nie zawiera tematów w formacie '### N.N. Tytuł'.")

    source_by_topic: dict[str, Path] = {}
    for path in source.parent.glob("*.md"):
        match = SOURCE_RE.match(path.name)
        if match:
            if path.is_symlink():
                raise MarkdownImportError(f"Plik źródłowy jest dowiązaniem: {path.name}.")
            key = f"{int(match.group(1))}.{int(match.group(2))}"
            if key in source_by_topic:
                raise MarkdownImportError(f"Więcej niż jeden plik źródłowy dla tematu {key}.")
            source_by_topic[key] = path

    result: list[Module] = []
    seen: set[str] = set()
    module_numbers = [module["number"] for module in modules]
    if len(module_numbers) != len(set(module_numbers)):
        raise MarkdownImportError("Powtórzony numer modułu w konspekcie.")
    for module in modules:
        topics: list[Topic] = []
        for item in module["topics"]:
            if item["number"] in seen:
                raise MarkdownImportError(f"Powtórzony temat w konspekcie: {item['number']}.")
            seen.add(item["number"])
            topics.append(Topic(
                module_number=module["number"],
                number=item["number"],
                title=item["title"],
                source=None if item.get("unplanned") else source_by_topic.get(item["number"]),
            ))
        result.append(Module(module["number"], module["title"], tuple(topics)))
    return tuple(result)



def split_markdown_chapters(markdown_text: str, root_title: str) -> list[tuple[str, str, bool]]:
    """Dzieli treść na rozdział główny i podrozdziały wyznaczone nagłówkami H2.

    Nagłówki H2 wewnątrz ogrodzonych bloków kodu pozostają zwykłą treścią.
    H3 i niższe poziomy nie dzielą książki, dzięki czemu zachowują hierarchię
    semantyczną wewnątrz podrozdziału. Fragmenty są zapisywane bez przepisywania
    treści; ich konkatenacja jest identyczna z wejściem.
    """
    lines = markdown_text.splitlines(keepends=True)
    boundaries: list[tuple[int, str]] = []
    fence_char: str | None = None
    fence_length = 0
    for index, line in enumerate(lines):
        stripped = line.lstrip()
        fence_match = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence_match:
            marker = fence_match.group(1)
            char = marker[0]
            if fence_char is None:
                fence_char, fence_length = char, len(marker)
            elif char == fence_char and len(marker) >= fence_length:
                fence_char, fence_length = None, 0
            continue
        if fence_char is not None:
            continue
        heading = re.match(r"^##[ \t]+(.+?)\s*#*\s*(?:\r?\n)?$", line)
        if heading:
            boundaries.append((index, heading.group(1).strip()))
    if not boundaries:
        return [(root_title, markdown_text, False)]

    parts: list[tuple[str, str, bool]] = []
    first_start = 0
    first_end = boundaries[0][0]
    root_content = "".join(lines[first_start:first_end])
    parts.append((root_title, root_content, False))
    for position, (start, heading_title) in enumerate(boundaries):
        end = boundaries[position + 1][0] if position + 1 < len(boundaries) else len(lines)
        parts.append((heading_title, "".join(lines[start:end]), True))
    return parts


_LOCAL_MD_LINK_RE = re.compile(
    r"(?P<prefix>!?\[[^\]]*\]\()(?P<destination><[^>]*>|[^)\s]+)(?P<suffix>[^)]*\))"
)
_HTML_URL_ATTR_RE = re.compile(
    r"(?P<prefix>\b(?:src|href|poster)\s*=\s*)(?P<quote>['\"])(?P<url>.*?)(?P=quote)",
    re.IGNORECASE,
)
_HTML_SRCSET_ATTR_RE = re.compile(
    r"(?P<prefix>\bsrcset\s*=\s*)(?P<quote>['\"])(?P<url>.*?)(?P=quote)",
    re.IGNORECASE,
)
_MARKDOWN_REFERENCE_RE = re.compile(
    r"^(?P<prefix>\s{0,3}\[[^\]]+\]:\s*)(?P<destination><[^>]*>|\S+)(?P<suffix>.*)$"
)
_CSS_URL_RE = re.compile(
    r"(?P<prefix>url\(\s*)(?P<quote>['\"]?)(?P<url>.*?)(?P=quote)(?P<suffix>\s*\))",
    re.IGNORECASE,
)


def _rewrite_local_asset_url(
    raw_url: str,
    source_root: Path,
    assets_root: Path,
    report: dict,
    copied: dict[str, str],
) -> str:
    """Kopiuje lokalny zasób do Book i zwraca bezpieczny URL względny."""
    from urllib.parse import quote, unquote, urlsplit, urlunsplit

    value = raw_url.strip()
    if not value or value.startswith("#"):
        return raw_url
    try:
        parsed = urlsplit(value)
    except ValueError:
        report["rejected"].append({"url": raw_url, "reason": "invalid_url"})
        return raw_url
    if parsed.scheme or parsed.netloc or value.startswith("//"):
        return raw_url
    if not parsed.path:
        return raw_url
    if parsed.path.startswith(("/", "\\")) or "\\" in parsed.path:
        report["rejected"].append({"url": raw_url, "reason": "absolute_or_backslash_path"})
        return raw_url
    try:
        decoded_path = unquote(parsed.path, errors="strict")
    except (UnicodeDecodeError, ValueError):
        report["rejected"].append({"url": raw_url, "reason": "invalid_url_encoding"})
        return raw_url
    if not decoded_path or "\x00" in decoded_path or "\\" in decoded_path:
        report["rejected"].append({"url": raw_url, "reason": "invalid_path"})
        return raw_url

    relative = Path(os.path.normpath(decoded_path))
    if not relative.parts or relative == Path("."):
        report["rejected"].append({"url": raw_url, "reason": "invalid_path"})
        return raw_url
    if relative.is_absolute() or relative.parts[0] == "..":
        report["rejected"].append({"url": raw_url, "reason": "path_traversal"})
        return raw_url
    candidate = source_root / relative
    lexical_relative = relative

    cursor = source_root
    for component in lexical_relative.parts:
        cursor = cursor / component
        if cursor.is_symlink():
            report["rejected"].append({"url": raw_url, "reason": "symlink"})
            return raw_url

    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(source_root)
    except (OSError, ValueError):
        report["missing"].append({"url": raw_url, "reason": "missing_or_outside_source"})
        return raw_url
    if not resolved.is_file():
        report["missing"].append({"url": raw_url, "reason": "not_a_file"})
        return raw_url

    key = lexical_relative.as_posix()
    if key not in copied:
        target = assets_root / lexical_relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(resolved, target)
        copied[key] = "assets/" + quote(key, safe="/-._~")
        report["copied"].append({"source": key, "destination": copied[key]})

    rewritten_path = copied[key]
    return urlunsplit(("", "", rewritten_path, parsed.query, parsed.fragment))


def _rewrite_srcset(
    value: str, source_root: Path, assets_root: Path, report: dict, copied: dict[str, str]
) -> str:
    """Przepisuje adresy srcset, nie rozcinając przecinki wewnątrz data URL."""
    candidate_re = re.compile(
        r"(?P<url>data:[^\s]+|[^,\s]+)(?P<descriptor>\s+[^,]+)?(?P<separator>\s*,\s*|$)",
        re.IGNORECASE,
    )
    output: list[str] = []
    cursor = 0
    for match in candidate_re.finditer(value):
        output.append(value[cursor:match.start()])
        updated = _rewrite_local_asset_url(
            match.group("url"), source_root, assets_root, report, copied
        )
        output.append(updated)
        output.append(match.group("descriptor") or "")
        output.append(match.group("separator") or "")
        cursor = match.end()
    output.append(value[cursor:])
    return "".join(output)


def _rewrite_css_urls(
    value: str, source_root: Path, assets_root: Path, report: dict, copied: dict[str, str]
) -> str:
    """Przepisuje lokalne url(...) w deklaracjach CSS."""
    def replace(match: re.Match) -> str:
        updated = _rewrite_local_asset_url(
            match.group("url").strip(), source_root, assets_root, report, copied
        )
        return (
            match.group("prefix") + match.group("quote") + updated
            + match.group("quote") + match.group("suffix")
        )
    return _CSS_URL_RE.sub(replace, value)


def _rewrite_markdown_assets(
    markdown_text: str,
    source_file: Path,
    chapter_dir: Path,
    report: dict,
    copied: dict[str, str],
) -> str:
    """Przepisuje lokalne odwołania Markdown, HTML, srcset i CSS."""
    source_root = source_file.parent.resolve()
    assets_root = chapter_dir / "assets"

    def rewrite_destination(destination: str) -> str:
        wrapped = destination.startswith("<") and destination.endswith(">")
        raw_url = destination[1:-1] if wrapped else destination
        updated = _rewrite_local_asset_url(
            raw_url, source_root, assets_root, report, copied
        )
        return f"<{updated}>" if wrapped else updated

    def markdown_replace(match: re.Match) -> str:
        return (
            match.group("prefix")
            + rewrite_destination(match.group("destination"))
            + match.group("suffix")
        )

    def html_replace(match: re.Match) -> str:
        updated = _rewrite_local_asset_url(
            match.group("url"), source_root, assets_root, report, copied
        )
        return match.group("prefix") + match.group("quote") + updated + match.group("quote")

    def srcset_replace(match: re.Match) -> str:
        updated = _rewrite_srcset(
            match.group("url"), source_root, assets_root, report, copied
        )
        return match.group("prefix") + match.group("quote") + updated + match.group("quote")

    output: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    in_style_block = False
    for line in markdown_text.splitlines(keepends=True):
        stripped = line.lstrip()
        fence_match = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence_match:
            marker = fence_match.group(1)
            if fence_char is None:
                fence_char, fence_length = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_length:
                fence_char, fence_length = None, 0
            output.append(line)
            continue
        if fence_char is not None:
            output.append(line)
            continue

        rewritten = line
        newline = "\r\n" if rewritten.endswith("\r\n") else (
            "\n" if rewritten.endswith("\n") else ""
        )
        body = rewritten[:-len(newline)] if newline else rewritten
        reference = _MARKDOWN_REFERENCE_RE.match(body)
        if reference:
            rewritten = (
                reference.group("prefix")
                + rewrite_destination(reference.group("destination"))
                + reference.group("suffix")
                + newline
            )

        rewritten = _LOCAL_MD_LINK_RE.sub(markdown_replace, rewritten)
        rewritten = _HTML_SRCSET_ATTR_RE.sub(srcset_replace, rewritten)
        rewritten = _HTML_URL_ATTR_RE.sub(html_replace, rewritten)

        if re.search(r"<\s*style\b", rewritten, re.IGNORECASE):
            in_style_block = True
        if in_style_block or re.search(r"\bstyle\s*=", rewritten, re.IGNORECASE):
            rewritten = _rewrite_css_urls(
                rewritten, source_root, assets_root, report, copied
            )
        if re.search(r"</\s*style\s*>", rewritten, re.IGNORECASE):
            in_style_block = False

        output.append(rewritten)
    return "".join(output)


def import_markdown_course(
    source: str | Path,
    destination: str | Path,
    *,
    title: str | None = None,
    short_name: str | None = None,
    module_numbers: tuple[int, ...] | None = None,
) -> dict:
    """Tworzy kurs w formacie loadera; nie nadpisuje istniejących danych."""
    source_path = Path(source).resolve()
    destination_path = Path(destination).resolve()
    if not source_path.is_file() or source_path.name != "course.md":
        raise MarkdownImportError("Źródłem musi być istniejący plik course.md.")
    if destination_path == source_path.parent or source_path.parent in destination_path.parents:
        raise MarkdownImportError("Katalog docelowy nie może znajdować się wewnątrz źródeł.")
    if destination_path.exists() and any(destination_path.iterdir()):
        raise MarkdownImportError(
            f"Katalog docelowy {destination_path} nie jest pusty; import przerwany bez nadpisywania."
        )

    all_modules = parse_outline(source_path)
    available = {module.number for module in all_modules}
    if module_numbers is not None:
        requested = set(module_numbers)
        if not requested or requested - available or len(requested) != len(module_numbers):
            raise MarkdownImportError("Wybór modułów jest pusty, powtórzony lub nieznany.")
        if not short_name:
            raise MarkdownImportError("Wybór modułów wymaga jawnej, odrębnej nazwy skróconej kursu.")
        modules = tuple(module for module in all_modules if module.number in requested)
    else:
        modules = all_modules
    omitted = sorted(available - {module.number for module in modules})
    width = max(2, len(str(max(available))))
    course_title = (title or " ".join(source_path.parent.name.split("-"))).strip()
    course_short = (short_name or _slug(source_path.parent.name)[:40]).strip()
    if not course_title or not course_short:
        raise MarkdownImportError("Tytuł i nazwa skrócona kursu nie mogą być puste.")

    destination_path.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source_path, destination_path / "course.md")
    summary = "# " + course_title + "\n\nZakres importu: moduły " + ", ".join(str(m.number) for m in modules) + ".\n"
    if omitted:
        summary += "\nWybrana część programu, nie pełny kurs.\n"
    (destination_path / "description.md").write_text(summary, encoding="utf-8")

    course_config = {
        "format_version": "1.0",
        "course": {
            "full_name": course_title,
            "short_name": course_short,
            "visible": 0,
            "format": "topics",
            "lang": "pl",
        },
        "description": {"format": "markdown", "markdown_file": "description.md"},
        "metadata": {
            "source_format": "markdown-outline",
            "source_file": source_path.name,
            "importer": "magic_moodle.markdown_import",
        },
    }
    (destination_path / "course.yaml").write_text(
        yaml.safe_dump(course_config, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    section_summaries: list[dict] = []
    missing: list[dict] = []
    imported: list[dict] = []
    sections_root = destination_path / "sections"
    sections_root.mkdir()

    for module in modules:
        section_name = f"{module.number:0{width}d}-modul-{_slug(module.title)[:48]}"
        section_path = sections_root / section_name
        section_path.mkdir()
        activities: list[dict] = []
        summary_lines = [f"# {module.number}. {module.title}", "", "## Tematy ujęte w konspekcie", ""]
        for topic in module.topics:
            if topic.source is None:
                missing.append({
                    "module": module.number,
                    "topic": topic.number,
                    "title": topic.title,
                    "status": "missing_source_file",
                })
                summary_lines.append(f"- {topic.number}. {topic.title} — brak pliku treści")
                continue

            activity_ref = f"book-{topic.number.replace('.', '-')}-{_slug(topic.title)[:42]}"
            activity_path = section_path / activity_ref
            chapters_path = activity_path / "chapters"
            chapters_path.mkdir(parents=True)
            source_text = _read_source(topic.source)
            chapter_parts = split_markdown_chapters(source_text, f"{topic.number}. {topic.title}")
            chapter_entries: list[dict] = []
            asset_report = {"copied": [], "missing": [], "rejected": []}
            copied_assets: dict[str, str] = {}
            for chapter_index, (chapter_title, chapter_text, is_subchapter) in enumerate(chapter_parts, start=1):
                chapter_name = f"{chapter_index:02d}-{_slug(chapter_title)[:52]}.md"
                rewritten_text = _rewrite_markdown_assets(
                    chapter_text, topic.source, chapters_path, asset_report, copied_assets
                )
                (chapters_path / chapter_name).write_text(rewritten_text, encoding="utf-8")
                chapter_entries.append({
                    "title": chapter_title,
                    "subchapter": is_subchapter,
                    "content_file": f"chapters/{chapter_name}",
                    "hidden": False,
                })
            book_config = {
                "book": {
                    "name": f"{topic.number}. {topic.title}",
                    "intro": f"Materiał źródłowy zaimportowany z pliku {topic.source.name}.",
                    "intro_format": "markdown",
                    "numbering": 1,
                    "customtitles": 0,
                    "chapters": chapter_entries,
                }
            }
            (activity_path / "book.yaml").write_text(
                yaml.safe_dump(book_config, allow_unicode=True, sort_keys=False),
                encoding="utf-8",
            )
            activities.append({
                "type": "book",
                "ref": activity_ref,
                "name": f"{topic.number}. {topic.title}",
            })
            imported.append({
                "module": module.number,
                "topic": topic.number,
                "title": topic.title,
                "source_file": topic.source.name,
                "activity_ref": activity_ref,
                "assets": asset_report,
            })
            summary_lines.append(f"- {topic.number}. {topic.title}")

        section_config = {
            "id": module.number,
            "name": f"Moduł {module.number}: {module.title}",
            "visible": 1,
            "summary": {"format": "markdown", "markdown_file": "section.md"},
            "modules": activities,
        }
        (section_path / "section.yaml").write_text(
            yaml.safe_dump(section_config, allow_unicode=True, sort_keys=False),
            encoding="utf-8",
        )
        (section_path / "section.md").write_text("\n".join(summary_lines) + "\n", encoding="utf-8")
        section_summaries.append({
            "module": module.number,
            "title": module.title,
            "topics_in_outline": len(module.topics),
            "activities_created": len(activities),
        })

    report = {
        "source": str(source_path),
        "destination": str(destination_path),
        "modules": len(modules),
        "selected_modules": [module.number for module in modules],
        "omitted_modules": omitted,
        "scope": "partial" if omitted else "full",
        "topics_in_outline": sum(len(module.topics) for module in modules),
        "activities_created": len(imported),
        "missing_topics": missing,
        "sections": section_summaries,
        "activities": imported,
        "assets": {
            "copied": sum(len(item["assets"]["copied"]) for item in imported),
            "missing": [
                {"topic": item["topic"], **asset}
                for item in imported for asset in item["assets"]["missing"]
            ],
            "rejected": [
                {"topic": item["topic"], **asset}
                for item in imported for asset in item["assets"]["rejected"]
            ],
        },
        "quiz_policy": "No quizzes or answer keys are generated from headings or prose.",
        "mbz_status": "not_generated",
    }
    (destination_path / "import-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report
