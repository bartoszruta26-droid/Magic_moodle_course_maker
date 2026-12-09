"""Import konspektu Markdown do jawnego modelu katalogowego kursu."""
from __future__ import annotations

import json
import os
import re
import shutil
import unicodedata
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

import yaml
from markdown_it import MarkdownIt
from markdown_it.token import Token

from .book_options import MAX_BOOK_CHAPTERS


# A dotted module identifier is not an integer followed by a title.
MODULE_RE = re.compile(r"^Moduł\s+(\d+)(?:\.(?!\d)\s*|\s+)(.+?)\s*$", re.IGNORECASE)
# A third contiguous numeric component is a subsection, even before punctuation.
# A title beginning with a digit must be separated from the final dot by a space.
TOPIC_RE = re.compile(r"^(\d+)\.(\d+)(?:\.(?!\d)\s*|\s+)(.+?)\s*$")
MODULE_ID_ONLY_RE = re.compile(r"^Moduł\s+(\d+)\.?\s*$", re.IGNORECASE)
TOPIC_ID_ONLY_RE = re.compile(r"^(\d+\.\d+)\.?\s*$")
TOPIC_HEADING_TAGS = {"h2", "h3", "h4", "h5", "h6"}
SOURCE_RE = re.compile(r"^(\d+)_(\d+)_.*\.(?:md|markdown)$", re.IGNORECASE)
MAX_SOURCE_BYTES = 10 * 1024 * 1024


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
        with path.open(encoding="utf-8", newline="") as stream:
            return stream.read()
    except (OSError, UnicodeError) as exc:
        raise MarkdownImportError(f"Nie można odczytać {path}: {exc}") from exc


def _source_lines(text: str) -> list[str]:
    """Match the parser's CR/LF line map without splitting on Unicode separators."""
    return re.split(r"(?<=\n)|(?<=\r)(?!\n)", text)


_LABEL_HTML_FORMAT = re.compile(
    r"(?:</(?:em|strong|b|i|span|small|mark|sub|sup)\s*>|"
    r"<(?:em|strong|b|i|span|small|mark|sub|sup)"
    r"(?:\s+(?:class|lang|dir)\s*=\s*(?:\"[^\"]*\"|'[^']*'))*\s*>)",
    re.I,
)
_LABEL_HTML_BREAK = re.compile(r"<br\s*/?>", re.I)
_EMPTY_ANCHOR_OPEN = re.compile(r"""<a\s+(?:id|name)\s*=\s*(?:"[^\s"<>]+"|'[^\s'<>]+')\s*>""", re.I)
_EMPTY_ANCHOR_CLOSE = re.compile(r"</a\s*>", re.I)


def _is_html_comment(token: Token) -> bool:
    return (
        token.type == "html_inline"
        and token.content.startswith("<!--")
        and token.content.endswith("-->")
    )


def _without_empty_anchors(children: tuple[Token, ...]) -> Iterator[Token]:
    """Ignore paired, empty fragment targets in labels, never in the source."""
    index = 0
    while index < len(children):
        token = children[index]
        if token.type == "html_inline" and _EMPTY_ANCHOR_OPEN.fullmatch(token.content):
            end = index + 1
            while (
                end < len(children)
                and children[end].type == "text"
                # Markdown decodes &nbsp; and numeric entities into text tokens.
                and not children[end].content.strip(" \t\u00a0")
            ):
                end += 1
            if (
                end < len(children)
                and children[end].type == "html_inline"
                and _EMPTY_ANCHOR_CLOSE.fullmatch(children[end].content)
            ):
                index = end + 1
                continue
        yield token
        index += 1


def _book_label_tokens(children: Iterable[Token]) -> Iterator[Token]:
    """Flatten image alternatives and basic inline HTML formatting in Book labels."""
    for child in children:
        if _is_html_comment(child):
            continue
        if child.type == "image":
            yield from _book_label_tokens(child.children or ())
        elif child.type == "html_inline" and _LABEL_HTML_FORMAT.fullmatch(child.content):
            continue
        elif child.type == "html_inline" and _LABEL_HTML_BREAK.fullmatch(child.content):
            yield Token("hardbreak", "br", 0)
        else:
            yield child


def _mixed_outline_title(
    children: Iterable[Token], emphasis: set[str], breaks: set[str], tag: str
) -> str | None:
    """Recover an explicit outline number preceding decorated title text."""
    # An explicitly numbered module or topic at the wrong level is recognized so the
    # outline validator can report the wrong heading level.
    if tag != "h1" and tag not in TOPIC_HEADING_TAGS:
        return None
    patterns = ((MODULE_RE, MODULE_ID_ONLY_RE), (TOPIC_RE, TOPIC_ID_ONLY_RE))
    plain: list[str] = []
    visible: list[str] = []
    seen_special = False
    for child in children:
        if child.type == "html_inline":
            seen_special = True
            if _LABEL_HTML_FORMAT.fullmatch(child.content):
                continue
            if _LABEL_HTML_BREAK.fullmatch(child.content):
                visible.append("\n")
                continue
            return None
        if child.type == "image":
            seen_special = True
            visible.append("".join(
                "\n" if alt.type in breaks else alt.content
                for alt in _book_label_tokens((child,))
                if alt.type in ({"text", "code_inline"} | breaks)
            ))
            continue
        if child.type in {"code_inline", "link_open", "link_close"}:
            seen_special = True
        elif child.type not in emphasis | breaks | {"text"}:
            return None
        if child.type in emphasis | {"link_open", "link_close"}:
            continue
        value = "\n" if child.type in breaks else child.content
        visible.append(value)
        if not seen_special:
            plain.append(value)
    # A dummy title allows a complete plain prefix even if its entire title
    # follows in the link/code/image. An example number inside that markup
    # cannot supply any part of the prefix.
    if not seen_special:
        return None
    prefix = "".join(plain).lstrip() + " title"
    title = re.sub(r"[^\S\n]*\n[^\S\n]*", " ", "".join(visible)).strip()
    # Formatting-only titles still identify a structural heading. Return
    # its visible ID so the regular missing-title check handles it.
    for pattern, id_only in patterns:
        if pattern.match(prefix) and (pattern.match(title) or id_only.fullmatch(title)):
            return title
    return None


def _top_level_headings(
    markdown_text: str,
    *,
    book_labels: bool = False,
) -> Iterator[tuple[int, str, str]]:
    """Yield source line, semantic tag and title for top-level headings."""
    # Ignore a UTF-8 signature for syntax only; source slices keep original bytes.
    tokens = MarkdownIt("commonmark").parse(markdown_text.removeprefix("\ufeff"))
    for index, token in enumerate(tokens):
        if (
            token.type == "heading_open"
            and token.level == 0
            and token.map is not None
        ):
            inline = tokens[index + 1]
            title = inline.content
            # Book labels use visible code and link text, not their markup.
            # Outline IDs still treat them literally, so an example number
            # cannot become a real lesson identifier.
            original_children = inline.children or ()
            # Comments are editorial source, not a visible heading label.
            # Ignore comments first so a comment-only fragment target is empty.
            uncommented = tuple(child for child in original_children if not _is_html_comment(child))
            children = tuple(_without_empty_anchors(uncommented))
            emphasis = {"em_open", "em_close", "strong_open", "strong_close"}
            if book_labels:
                emphasis.update({"link_open", "link_close"})
            breaks = {"softbreak", "hardbreak"}
            readable = emphasis | {"text"} | breaks
            if book_labels:
                readable.add("code_inline")
            label_tokens = tuple(_book_label_tokens(children)) if book_labels else children
            if original_children and all(child.type in readable for child in label_tokens):
                title = "".join(
                    "\n" if child.type in breaks else child.content
                    for child in label_tokens if child.type not in emphasis
                )
            elif not book_labels:
                # The same explicitly numbered title should not change
                # merely because its number is emphasized.
                title = _mixed_outline_title(children, emphasis, breaks, token.tag) or title
            title = re.sub(r"[^\S\n]*\n[^\S\n]*", " ", title)
            if len(children) != len(original_children):
                title = title.strip()
            yield token.map[0], token.tag, title


def parse_outline(source: Path) -> tuple[Module, ...]:
    """Odczytuje wyłącznie jawne nagłówki modułów i tematów z course.md."""
    modules, _ = _parse_outline_with_sources(source, _read_source(source))
    return modules


def _parse_outline_with_sources(
    source: Path, outline: str
) -> tuple[tuple[Module, ...], list[dict[str, str]]]:
    modules: list[dict] = []
    current_module: dict | None = None
    seen_module_numbers: set[int] = set()
    inside_topic = False

    for index, tag, title in _top_level_headings(outline):
        # A leading H1 can be the document title. Lower headings inside
        # a lesson can be prose rather than part of the course outline.
        module_heading = tag in TOPIC_HEADING_TAGS or (tag == "h1" and bool(modules))
        is_nested_prose = tag in {"h4", "h5", "h6"} and inside_topic
        module_id_only = MODULE_ID_ONLY_RE.fullmatch(title) if module_heading else None
        if module_id_only and not is_nested_prose:
            number = module_id_only.group(1)
            if tag != "h2":
                raise MarkdownImportError(
                    f"Wiersz {index + 1}: moduł {number} wymaga nagłówka H2 i tytułu."
                )
            raise MarkdownImportError(f"Wiersz {index + 1}: moduł {number} nie ma tytułu.")
        module_match = MODULE_RE.match(title) if module_heading else None
        if module_match:
            if tag in {"h4", "h5", "h6"} and inside_topic:
                # A module-like example in an existing lesson is still prose.
                continue
            number = int(module_match.group(1))
            if tag != "h2":
                raise MarkdownImportError(
                    f"Wiersz {index + 1}: moduł {number} wymaga nagłówka H2."
                )
            if number in seen_module_numbers:
                raise MarkdownImportError(f"Wiersz {index + 1}: powtórzony numer modułu {number}.")
            seen_module_numbers.add(number)
            current_module = {
                "number": number,
                "title": module_match.group(2).strip(),
                "topics": [],
            }
            modules.append(current_module)
            inside_topic = False
            continue

        # A lesson placeholder at the correct level is not ordinary prose:
        # otherwise its matching source file can silently be left out.
        # A numbered H1 can be the document title only before the first
        # module, not after a prose heading closes an existing module.
        topic_heading = tag in TOPIC_HEADING_TAGS or (tag == "h1" and bool(modules))
        topic_id_only = TOPIC_ID_ONLY_RE.fullmatch(title) if topic_heading else None
        if topic_id_only and not is_nested_prose:
            number = topic_id_only.group(1)
            if current_module is None:
                raise MarkdownImportError(
                    f"Wiersz {index + 1}: temat {number} nie ma nadrzędnego modułu ani tytułu."
                )
            if tag != "h3":
                raise MarkdownImportError(
                    f"Wiersz {index + 1}: temat {number} wymaga nagłówka H3 i tytułu."
                )
            raise MarkdownImportError(f"Wiersz {index + 1}: temat {number} nie ma tytułu.")

        topic_match = TOPIC_RE.match(title) if topic_heading else None
        if topic_match:
            # Lower headings are valid prose within an existing H3 lesson.
            if tag in {"h4", "h5", "h6"} and inside_topic:
                continue
            topic_number = f"{topic_match.group(1)}.{topic_match.group(2)}"
            if tag != "h3":
                raise MarkdownImportError(f"Wiersz {index + 1}: temat {topic_number} wymaga nagłówka H3.")
            if current_module is None:
                raise MarkdownImportError(f"Wiersz {index + 1}: temat {topic_number} nie ma nadrzędnego modułu.")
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
            inside_topic = True
        elif tag in {"h1", "h2"}:
            # A new top-level heading closes the previous module scope.
            current_module = None
            inside_topic = False
        elif tag == "h3":
            inside_topic = False

    if not modules:
        raise MarkdownImportError("Nie znaleziono nagłówków H2 „Moduł N. Tytuł” ani „Moduł N Tytuł” w konspekcie (ATX lub Setext).")
    if not any(module["topics"] for module in modules):
        raise MarkdownImportError("Konspekt nie zawiera tematów w formacie '### N.N. Tytuł' lub '### N.N Tytuł'.")

    source_by_topic: dict[str, Path] = {}
    # Let the case-insensitive filename rule decide which Markdown files count.
    for path in source.parent.iterdir():
        match = SOURCE_RE.match(path.name)
        if match and path.is_file():
            key = f"{int(match.group(1))}.{int(match.group(2))}"
            if key in source_by_topic:
                raise MarkdownImportError(f"Więcej niż jeden plik źródłowy dla tematu {key}.")
            source_by_topic[key] = path

    result: list[Module] = []
    seen: set[str] = set()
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
                source=source_by_topic.get(item["number"]),
            ))
        result.append(Module(module["number"], module["title"], tuple(topics)))
    unlisted = [
        {"topic": number, "source_file": source_by_topic[number].name, "status": "not_in_outline"}
        for number in sorted(source_by_topic.keys() - seen, key=lambda n: tuple(map(int, n.split("."))))
    ]
    return tuple(result), unlisted


def split_markdown_chapters(markdown_text: str, root_title: str) -> list[tuple[str, str, bool]]:
    """Dzieli treść na rozdział główny i podrozdziały wyznaczone nagłówkami H2.

    Obsługiwane są nagłówki H2 zapisane jako ATX (##) i Setext (podkreślenie).
    Nagłówki wewnątrz ogrodzonych bloków kodu pozostają zwykłą treścią.
    H3 i niższe poziomy nie dzielą książki, dzięki czemu zachowują hierarchię
    semantyczną wewnątrz podrozdziału. Fragmenty są zapisywane bez przepisywania
    treści; ich konkatenacja jest identyczna z wejściem.
    """
    lines = _source_lines(markdown_text)
    boundaries = [
        (index, title)
        for index, tag, title in _top_level_headings(markdown_text, book_labels=True)
        if tag == "h2" and title.strip()
    ]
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
    # Book assets are learner-facing; known quiz sources belong to a separate flow.
    if relative.suffix.casefold() == ".gift" or any(
        part.casefold() == "question-bank" for part in relative.parts[:-1]
    ):
        report["rejected"].append({"url": raw_url, "reason": "assessment_source"})
        return "#"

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

    literal_lines: set[int] = set()
    for token in MarkdownIt("commonmark").parse(markdown_text):
        if token.type in {"fence", "code_block"} and token.map is not None:
            literal_lines.update(range(*token.map))

    output: list[str] = []
    in_style_block = False
    for index, line in enumerate(_source_lines(markdown_text)):
        if index in literal_lines:
            output.append(line)
            continue

        rewritten = line
        newline = "\r\n" if rewritten.endswith("\r\n") else (
            rewritten[-1:] if rewritten.endswith(("\r", "\n")) else ""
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
) -> dict:
    """Tworzy kurs w formacie loadera; nie nadpisuje istniejących danych."""
    source_path = Path(source).resolve()
    destination_path = Path(destination).resolve()
    if not source_path.is_file() or source_path.name != "course.md":
        raise MarkdownImportError("Źródłem musi być istniejący plik course.md.")
    if destination_path == source_path.parent or source_path.parent in destination_path.parents:
        raise MarkdownImportError("Katalog docelowy nie może znajdować się wewnątrz źródeł.")
    # Report the first existing component that blocks the destination before
    # parsing or creating any output files. Path.exists() alone does not
    # distinguish a file on the path from an absent destination directory.
    for component in (destination_path, *destination_path.parents):
        if component.exists():
            if not component.is_dir():
                raise MarkdownImportError(
                    f"Ścieżka {component} nie jest katalogiem; import przerwany bez nadpisywania."
                )
            break
    if destination_path.exists() and any(destination_path.iterdir()):
        raise MarkdownImportError(
            f"Katalog docelowy {destination_path} nie jest pusty; import przerwany bez nadpisywania."
        )

    # Keep one exact UTF-8 snapshot for parsing and for the copied outline.
    # Otherwise an edit during preflight can produce an inconsistent course.
    outline = _read_source(source_path)
    modules, unlisted_sources = _parse_outline_with_sources(source_path, outline)
    course_title = " ".join(source_path.parent.name.split("-")) if title is None else title
    course_short = _slug(source_path.parent.name)[:40] if short_name is None else short_name
    if not isinstance(course_title, str) or not course_title.strip():
        raise MarkdownImportError("Tytuł kursu musi być niepustym tekstem.")
    if not isinstance(course_short, str) or not course_short.strip():
        raise MarkdownImportError("Nazwa skrócona kursu musi być niepustym tekstem.")
    course_title, course_short = course_title.strip(), course_short.strip()
    # A generated course should satisfy the same name constraints as the
    # local publish planner, before the importer writes the first file.
    if len(course_title) > 255 or any(ord(char) < 32 for char in course_title):
        raise MarkdownImportError("Tytuł kursu musi mieć do 255 znaków bez znaków sterujących.")
    if len(course_short) > 100 or any(ord(char) < 32 for char in course_short):
        raise MarkdownImportError("Nazwa skrócona kursu musi mieć do 100 znaków bez znaków sterujących.")

    # Resolve Book limits before the first write. Keep the validated parts so
    # the generated Book comes from the same source revision we just checked.
    prepared_chapters: dict[str, list[tuple[str, str, bool]]] = {}
    for module in modules:
        for topic in module.topics:
            if topic.source is None:
                continue
            parts = split_markdown_chapters(_read_source(topic.source), f"{topic.number}. {topic.title}")
            if len(parts) > MAX_BOOK_CHAPTERS:
                raise MarkdownImportError(
                    f"Temat {topic.number} ({topic.source.name}): książka nie może zawierać "
                    f"więcej niż {MAX_BOOK_CHAPTERS} rozdziałów."
                )
            for index, (chapter_title, _, _) in enumerate(parts, start=1):
                if len(chapter_title.strip()) > 255:
                    raise MarkdownImportError(
                        f"Temat {topic.number} ({topic.source.name}): tytuł rozdziału nr {index} "
                        "przekracza 255 znaków."
                    )
            prepared_chapters[topic.number] = parts

    destination_path.mkdir(parents=True, exist_ok=True)
    (destination_path / "course.md").write_bytes(outline.encode("utf-8"))

    course_config = {
        "format_version": "1.0",
        "course": {
            "full_name": course_title,
            "short_name": course_short,
            "visible": 0,
            "format": "topics",
            "lang": "pl",
        },
        "description": {"format": "markdown", "markdown_file": "course.md"},
        "metadata": {
            "source_format": "markdown-outline",
            "source_file": source_path.name,
            "importer": "magic_moodle.markdown_import",
            "source_section_order": [str(module.number) for module in modules],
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
        section_name = f"{module.number:02d}-modul-{_slug(module.title)[:48]}"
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
            chapter_parts = prepared_chapters.pop(topic.number)
            chapter_entries: list[dict] = []
            asset_report = {"copied": [], "missing": [], "rejected": []}
            copied_assets: dict[str, str] = {}
            for chapter_index, (chapter_title, chapter_text, is_subchapter) in enumerate(chapter_parts, start=1):
                chapter_name = f"{chapter_index:02d}-{_slug(chapter_title)[:52]}.md"
                rewritten_text = _rewrite_markdown_assets(
                    chapter_text, topic.source, chapters_path, asset_report, copied_assets
                )
                (chapters_path / chapter_name).write_bytes(rewritten_text.encode("utf-8"))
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
                "visible": 0,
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
            "visible": 0,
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
        "topics_in_outline": sum(len(module.topics) for module in modules),
        "activities_created": len(imported),
        "missing_topics": missing,
        "unlisted_sources": unlisted_sources,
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
