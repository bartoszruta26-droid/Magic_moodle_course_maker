"""Shared syntax checks for the portable manifest's explicit visibility flags."""


def valid_visibility_flag(value: object, *, allow_boolean: bool = True) -> bool:
    if type(value) is bool:
        return allow_boolean
    return type(value) is int and value in (0, 1)


def has_invalid_explicit_visibility(mapping: object) -> bool:
    return (isinstance(mapping, dict) and "visible" in mapping
            and not valid_visibility_flag(mapping["visible"]))
