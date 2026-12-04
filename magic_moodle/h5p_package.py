"""Read-only validation of an H5P package; no extraction or runtime execution."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile

MAX_ARCHIVE = 100 * 1024 * 1024
MAX_TOTAL = 250 * 1024 * 1024
MAX_MEMBER = 64 * 1024 * 1024
MAX_JSON = 8 * 1024 * 1024
MAX_ENTRIES = 10000
LIBRARY = re.compile(r"[A-Za-z][A-Za-z0-9]*(?:\.[A-Za-z0-9]+)+")


class H5PError(ValueError):
    pass


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise H5PError("Duplicate JSON key.")
        result[key] = value
    return result


def read_json(archive, name):
    info = archive.getinfo(name)
    if info.file_size > MAX_JSON:
        raise H5PError("Oversized JSON metadata.")
    try:
        def reject_constant(value):
            raise H5PError("Nonfinite JSON number: " + value)
        result = json.loads(archive.read(info).decode("utf-8"), object_pairs_hook=strict_object,
                            parse_constant=reject_constant)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise H5PError("Invalid JSON: " + name) from exc
    if not isinstance(result, dict):
        raise H5PError("Expected JSON object: " + name)
    return result


def dependency(value):
    if not isinstance(value, dict):
        raise H5PError("Invalid H5P dependency.")
    name = value.get("machineName")
    major, minor = value.get("majorVersion"), value.get("minorVersion")
    if not isinstance(name, str) or LIBRARY.fullmatch(name) is None:
        raise H5PError("Invalid library machine name.")
    if any(type(n) is not int or not 0 <= n <= 100000 for n in (major, minor)):
        raise H5PError("Invalid library version.")
    return name, major, minor


def package_index(archive):
    infos = archive.infolist()
    if not infos or len(infos) > MAX_ENTRIES:
        raise H5PError("Invalid ZIP member count.")
    seen, files, total = set(), {}, 0
    for info in infos:
        original = info.orig_filename
        name = info.filename
        bare = name[:-1] if info.is_dir() else name
        parts = bare.split("/")
        if ("\x00" in original or "\\" in name or not bare or PurePosixPath(bare).is_absolute()
            or any(p in {"", ".", ".."} for p in parts) or ":" in parts[0]):
            raise H5PError("Unsafe ZIP path.")
        key = bare.casefold()
        if key in seen:
            raise H5PError("Duplicate or case-colliding ZIP member.")
        seen.add(key)
        mode = stat.S_IFMT(info.external_attr >> 16)
        if mode not in (0, stat.S_IFDIR if info.is_dir() else stat.S_IFREG):
            raise H5PError("Nonregular ZIP member.")
        if info.flag_bits & 1:
            raise H5PError("Encrypted ZIP member.")
        if info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
            raise H5PError("Unsupported ZIP compression.")
        total += info.file_size
        if info.file_size > MAX_MEMBER or total > MAX_TOTAL:
            raise H5PError("ZIP expansion exceeds limit.")
        if info.file_size and info.compress_size == 0:
            raise H5PError("Invalid compressed size.")
        if info.is_dir():
            if info.file_size:
                raise H5PError("Nonempty directory entry.")
        else:
            files[name] = info
    file_keys = {f.casefold() for f in files}
    for name in files:
        parts = name.split("/")
        if any("/".join(parts[:i]).casefold() in file_keys
               for i in range(1, len(parts))):
            raise H5PError("ZIP file/directory collision.")
    return files, total


def inspect(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file() or path.suffix.lower() != ".h5p":
        raise H5PError("Expected regular .h5p file.")
    if not 1 <= path.stat().st_size <= MAX_ARCHIVE:
        raise H5PError("H5P archive size out of range.")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    try:
        with zipfile.ZipFile(path) as archive:
            files, total = package_index(archive)
            if not {"h5p.json", "content/content.json"} <= set(files):
                raise H5PError("Missing h5p.json or content/content.json.")
            meta = read_json(archive, "h5p.json")
            content = read_json(archive, "content/content.json")
            if not isinstance(meta.get("title"), str) or not meta["title"].strip():
                raise H5PError("Missing H5P title.")
            main = meta.get("mainLibrary")
            if not isinstance(main, str) or LIBRARY.fullmatch(main) is None:
                raise H5PError("Invalid mainLibrary.")
            deps = set()
            preloaded = set()
            for group in ("preloadedDependencies", "dynamicDependencies", "editorDependencies"):
                values = meta.get(group, [])
                if not isinstance(values, list):
                    raise H5PError("Invalid dependency array.")
                current = set()
                for item in values:
                    entry = dependency(item)
                    if entry in current:
                        raise H5PError("Duplicate dependency.")
                    current.add(entry)
                deps.update(current)
                if group == "preloadedDependencies":
                    preloaded = current
            if len({item[0] for item in deps}) != len(deps):
                raise H5PError("Conflicting dependency versions.")
            if main not in {item[0] for item in preloaded}:
                raise H5PError("mainLibrary missing from preloaded dependencies.")
            bundled = set()
            for name in sorted(files):
                if name.count("/") == 1 and name.endswith("/library.json"):
                    library = read_json(archive, name)
                    entry = dependency(library)
                    if entry in bundled:
                        raise H5PError("Duplicate bundled library.")
                    bundled.add(entry)
            # Verify CRC and actual streamed length for every entry, without extracting.
            for name, info in files.items():
                count = 0
                with archive.open(info) as member:
                    while chunk := member.read(1024 * 1024):
                        count += len(chunk)
                        if count > info.file_size or count > MAX_MEMBER:
                            raise H5PError("ZIP member exceeded declared size.")
                if count != info.file_size:
                    raise H5PError("ZIP member size mismatch.")
            return {"sha256": digest.hexdigest(), "members": len(files), "expanded_bytes": total,
                    "title": meta["title"], "main_library": main,
                    "dependencies": [list(x) for x in sorted(deps)],
                    "bundled_dependencies": [list(x) for x in sorted(deps & bundled)],
                    "external_dependencies": [list(x) for x in sorted(deps - bundled)],
                    "content_keys": sorted(content), "runtime_verified": False,
                    "moodle_import_verified": False, "publication_ready": False}
    except (zipfile.BadZipFile, RuntimeError, OSError, KeyError) as exc:
        raise H5PError("Unreadable H5P archive.") from exc
