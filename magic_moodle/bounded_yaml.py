"""Experimental bounded YAML course configuration loader, with safe native option."""
from __future__ import annotations

import yaml
from yaml.events import (AliasEvent, MappingStartEvent, MappingEndEvent,
                         SequenceStartEvent, SequenceEndEvent)

MAX_BYTES = 2 * 1024 * 1024
MAX_DEPTH = 64
MAX_EVENTS = 200_000


class YAMLPolicyError(ValueError):
    pass


def load_bounded_mapping(source: str, *, backend: str = "auto") -> dict:
    if backend not in {"auto", "python", "c"}:
        raise YAMLPolicyError("Unknown safe YAML backend.")
    if not isinstance(source, str) or len(source.encode("utf-8")) > MAX_BYTES:
        raise YAMLPolicyError("YAML size limit exceeded.")
    native = getattr(yaml, "CSafeLoader", None)
    if backend == "c" and native is None:
        raise YAMLPolicyError("Native safe YAML loader unavailable.")
    loader = yaml.SafeLoader if backend == "python" else native or yaml.SafeLoader
    depth = 0
    # Deliberately reject aliases in this experimental profile. The production
    # loader is unchanged until compatibility with existing courses is audited.
    try:
        for index, event in enumerate(yaml.parse(source, Loader=loader)):
            if index >= MAX_EVENTS:
                raise YAMLPolicyError("YAML event limit exceeded.")
            if isinstance(event, AliasEvent):
                raise YAMLPolicyError("YAML aliases are not allowed in bounded course configuration.")
            if isinstance(event, (MappingStartEvent, SequenceStartEvent)):
                depth += 1
                if depth > MAX_DEPTH:
                    raise YAMLPolicyError("YAML nesting limit exceeded.")
            elif isinstance(event, (MappingEndEvent, SequenceEndEvent)):
                depth -= 1
        data = yaml.load(source, Loader=loader)
    except (yaml.YAMLError, RecursionError, UnicodeError) as exc:
        raise YAMLPolicyError("Invalid safe YAML configuration.") from exc
    if not isinstance(data, dict):
        raise YAMLPolicyError("Expected a YAML mapping.")
    return data
