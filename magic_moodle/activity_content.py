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
