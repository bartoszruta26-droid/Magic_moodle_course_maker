"""Shared glossary preflight for validation and portable JSON export."""
from __future__ import annotations

import hashlib


def glossary_issue(entries: object) -> tuple[str, str] | None:
    if not isinstance(entries, list) or not entries:
        return "GLOSSARY_ENTRIES_MISSING", "brak listy haseł."
    if len(entries) > 500:
        return "GLOSSARY_ENTRY_COUNT_INVALID", "przekroczono limit 500 haseł."
    seen_terms: set[str] = set()
    seen_source_ids: set[str] = set()
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict) or any(
            not isinstance(entry.get(key), str) or not entry[key].strip()
            for key in ("term", "definition")
        ):
            return "GLOSSARY_ENTRY_INVALID", f"niepełne hasło nr {index}."
        term = entry["term"].strip()
        if len(term) > 255:
            return "GLOSSARY_TERM_TOO_LONG", f"nazwa hasła nr {index} przekracza 255 znaków."
        entry_format = entry.get("format", "html")
        if not isinstance(entry_format, str) or entry_format not in ("html", "markdown", "plain"):
            return ("GLOSSARY_ENTRY_FORMAT_INVALID",
                    f"format hasła nr {index} musi być html, markdown lub plain.")
        term_key = term.casefold()
        if term_key in seen_terms:
            return "GLOSSARY_TERM_DUPLICATE", f"powtórzone hasło nr {index}."
        seen_terms.add(term_key)
        explicit_id = entry.get("source_id", entry.get("id"))
        if explicit_id is None:
            source_key = "term-" + hashlib.sha256(term_key.encode("utf-8")).hexdigest()[:32]
        else:
            source_key = explicit_id.strip() if isinstance(explicit_id, str) else ""
            if (not 1 <= len(source_key) <= 100
                    or not all(ch.isascii() and (ch.isalnum() or ch in "._-") for ch in source_key)):
                return ("GLOSSARY_SOURCE_ID_INVALID", f"source_id hasła nr {index} musi mieć 1–100 "
                        "znaków ASCII (litery, cyfry, kropki, myślniki lub podkreślenia).")
        if source_key in seen_source_ids:
            return "GLOSSARY_SOURCE_ID_DUPLICATE", f"powtórzony source_id hasła nr {index}."
        seen_source_ids.add(source_key)
    return None
