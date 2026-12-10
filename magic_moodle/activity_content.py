"""Shared snapshot requirements for single-source Moodle activities."""
from __future__ import annotations


SINGLE_SOURCE_KINDS = frozenset({"page", "label", "file"})


def single_source_content_issue(kind: str, content: object) -> str | None:
    if kind not in SINGLE_SOURCE_KINDS:
        return None
    if not isinstance(content, dict) or not content:
        return "SINGLE_SOURCE_CONTENT_MISSING"
    if len(content) != 1:
        return "SINGLE_SOURCE_CONTENT_MULTIPLE"
    return None


def activity_map_issue(activity) -> tuple[str, str] | None:
    """Check the shared container shape before validation or export reads it."""
    for field in ("config", "resource"):
        if not isinstance(getattr(activity, field), dict):
            return f"ACTIVITY_{field.upper()}_INVALID", f"pole {field!r} musi być obiektem."
    if not isinstance(activity.content, dict) or any(
        not isinstance(ref, str) or not ref.strip() or not isinstance(text, str)
        for ref, text in activity.content.items()
    ):
        return ("ACTIVITY_CONTENT_MAP_INVALID",
                "nazwy źródeł i ich treść muszą być tekstem; nazwy nie mogą być puste.")
    try:
        for ref, text in activity.content.items():
            ref.encode("utf-8")
            text.encode("utf-8")
    except UnicodeEncodeError:
        return ("ACTIVITY_CONTENT_ENCODING_INVALID",
                "nazwy źródeł i ich treść muszą dać się zapisać jako UTF-8.")
    return None
