"""Read-only inventory of functions exposed to the configured Moodle service."""
from __future__ import annotations

import json

from .moodle_api import MoodleClient, MoodleConfig, MoodleAPIError

STANDARD = {
    "core_webservice_get_site_info", "core_course_get_courses_by_field",
    "core_course_get_contents", "core_course_get_categories", "core_course_create_courses",
}
COMPANION = {
    "local_magicmoodle_update_section", "local_magicmoodle_create_book",
    "local_magicmoodle_create_resource", "local_magicmoodle_create_quiz",
}


def inspect_capabilities(client: MoodleClient) -> dict:
    site = client.site_info()
    exposed = site.get("functions")
    if not isinstance(exposed, list) or any(not isinstance(item, dict) or not isinstance(item.get("name"), str) for item in exposed):
        raise MoodleAPIError("Moodle did not return a valid function inventory.")
    functions = {item["name"] for item in exposed}
    return {"release": site.get("release"), "version": site.get("version"),
            "standard_available": sorted(STANDARD & functions),
            "companion_available": sorted(COMPANION & functions),
            "pilot_missing": sorted((COMPANION | {"core_course_get_courses_by_field",
                                                 "core_course_create_courses"}) - functions),
            "course_read_available": "local_magicmoodle_course_snapshot" in functions,
            "course_edit_available": "local_magicmoodle_edit_course_content" in functions,
            "media_read_available": "local_magicmoodle_read_media_chunk" in functions,
            "upload_enabled": site.get("uploadfiles"),
            "remote_writes": 0,
            "note": "Function exposure does not prove per-course capability or restore support."}


def main() -> int:
    try:
        result = inspect_capabilities(MoodleClient(MoodleConfig.from_env()))
    except MoodleAPIError:
        print("Moodle capability discovery failed; check the authorized connection outside chat.")
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
