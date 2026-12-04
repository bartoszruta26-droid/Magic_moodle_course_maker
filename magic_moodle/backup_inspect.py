"""Inspect a native course backup without extracting files or modifying Moodle."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import tarfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

MAX_XML = 32 * 1024 * 1024
MEDIA_RE = re.compile(r"\.(mp4|m4v|mov|webm|mkv|avi|mp3|wav|flac|ogg|m4a|jpg|jpeg|png|tiff|webp)$", re.I)


def inspect_backup(directory: Path) -> dict:
    directory = directory.resolve(strict=True)
    manifest_path = directory / "manifest.json"
    if manifest_path.is_symlink() or manifest_path.stat().st_size > 2 * 1024 * 1024:
        raise ValueError("Manifest too large.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("Invalid native backup manifest.")
    filename = manifest.get("archive")
    if (manifest.get("format") != "magic-moodle-native-backup-v1" or manifest.get("users") is not False
            or manifest.get("status") != "native_created" or manifest.get("profile") not in {"full", "compact"}
            or not isinstance(filename, str) or Path(filename).name != filename or not filename.endswith(".mbz")):
        raise ValueError("Invalid native backup manifest.")
    archive_path = directory / filename
    if archive_path.is_symlink() or archive_path.stat().st_size != manifest.get("bytes"):
        raise ValueError("Unexpected archive file or size.")
    with archive_path.open("rb") as stream:
        digest = hashlib.sha256()
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
        if digest.hexdigest() != manifest.get("sha256"):
            raise ValueError("Backup digest mismatch.")
    iszip = zipfile.is_zipfile(archive_path)
    with (zipfile.ZipFile(archive_path) if iszip else tarfile.open(archive_path, "r:gz")) as archive:
        if iszip:
            names = archive.namelist()
            def read(name):
                if archive.getinfo(name).file_size > MAX_XML:
                    raise ValueError("XML member too large.")
                return archive.read(name)
        else:
            names = archive.getnames()
            def read(name):
                member = archive.getmember(name)
                if not member.isfile() or member.size > MAX_XML:
                    raise ValueError("Invalid XML member.")
                with archive.extractfile(member) as stream:
                    return stream.read(MAX_XML + 1)
        if any(name.startswith("/") or "\\" in name or ".." in name.split("/") for name in names):
            raise ValueError("Unsafe archive member path.")
        if len(names) != len(set(names)):
            raise ValueError("Duplicate archive members.")
        if not {"moodle_backup.xml", "course/course.xml", "files.xml"}.issubset(names):
            raise ValueError("Required native Moodle metadata missing.")
        root = ET.fromstring(read("moodle_backup.xml"))
        settings = {s.findtext("name"): s.findtext("value") for s in root.findall(".//setting")}
        if [s.findtext("value") for s in root.findall(".//setting") if s.findtext("name") == "users"] != ["0"]:
            raise ValueError("User data exclusion not confirmed in native metadata.")
        course = ET.fromstring(read("course/course.xml"))
        native_id = root.findtext(".//original_course_id") or course.get("id")
        if native_id is None or int(native_id) != manifest.get("courseid"):
            raise ValueError("Native course identity does not match manifest.")
        if manifest.get("site_sha256") is not None:
            native_url = root.findtext(".//original_wwwroot")
            if not native_url or hashlib.sha256(native_url.rstrip("/").encode()).hexdigest() != manifest["site_sha256"]:
                raise ValueError("Native Moodle site identity does not match manifest.")
        if manifest["profile"] == "full" and manifest.get("excluded_resources"):
            raise ValueError("Full profile cannot declare excluded resources.")
        files = ET.fromstring(read("files.xml"))
        threshold = manifest.get("threshold_bytes")
        if type(threshold) is not int or threshold < 1:
            raise ValueError("Invalid media threshold.")
        large = []
        for f in files.findall(".//file"):
            name = f.findtext("filename", "")
            mime = f.findtext("mimetype", "")
            size = int(f.findtext("filesize", "0"))
            if size > threshold and (mime.split("/")[0].lower() in {"audio", "video", "image"} or MEDIA_RE.search(name)):
                large.append({"filename": name, "bytes": size})
        if manifest["profile"] == "compact" and large:
            raise ValueError("Large multimedia still present in compact native backup.")
        for item in manifest.get("excluded_resources", []):
            prefix = "activities/resource_" + str(item["cmid"]) + "/"
            if any(name.startswith(prefix) for name in names):
                raise ValueError("Excluded Resource is present in backup.")
    return {"profile": manifest["profile"], "sha256": manifest["sha256"], "large_media": large,
            "courseid": manifest.get("courseid"), "site_sha256": manifest.get("site_sha256"),
            "excluded_resources": manifest.get("excluded_resources", []), "archive_verified": True,
            "restore_verified": False, "users": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    print(json.dumps(inspect_backup(args.directory), ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
