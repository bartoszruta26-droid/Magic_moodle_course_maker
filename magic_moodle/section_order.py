"""Validate section ordering stored in portable course metadata."""
from __future__ import annotations


def inconsistent_section_order(metadata: dict, section_ids: list[str]) -> str | None:
    """Return the location of the first declared order inconsistent with the model."""
    key = "source_section_order"
    nested = metadata.get("metadata")
    for container, path in ((metadata, f"metadata.{key}"), (nested, f"metadata.metadata.{key}")):
        if isinstance(container, dict) and key in container:
            order = container[key]
            if not isinstance(order, list) or order != section_ids:
                return path
    return None
