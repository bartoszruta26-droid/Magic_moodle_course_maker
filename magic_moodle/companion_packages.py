"""Build and independently verify deterministic local companion ZIP packages."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile

MOODLE = "moodle-plugin/local/magicmoodle"
CHATGPT = "plugins/magic-moodle-course-maker-plugin"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sources(root, relative, prefix, allowed):
    directory = root / relative
    if not directory.is_dir() or directory.is_symlink():
        raise ValueError("Missing or unsafe package directory.")
    result = {}
    for path in sorted(directory.rglob("*")):
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise ValueError("Unsafe package path.")
        if path.is_dir():
            continue
        name = path.relative_to(directory).as_posix()
        if not path.is_file() or not allowed(name):
            raise ValueError("Unexpected package member: " + name)
        if path.stat().st_size > 10 * 1024 * 1024:
            raise ValueError("Package member too large.")
        result[prefix + name] = path.read_bytes()
    if not result:
        raise ValueError("Empty companion package.")
    return result


def zip_package(destination, members):
    with zipfile.ZipFile(destination, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(members.items()):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, data)
    return verify_zip(destination, members)


def verify_zip(path, expected):
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        if len(names) != len(set(names)) or set(names) != set(expected):
            raise ValueError("Unexpected or duplicate archive members.")
        for info in infos:
            member = PurePosixPath(info.filename)
            if (member.is_absolute() or any(part in {"", ".", ".."} for part in info.filename.split("/"))
                    or "\\" in info.filename or ":" in info.filename or info.is_dir()):
                raise ValueError("Unsafe archive member.")
            if stat.S_IFMT(info.external_attr >> 16) != stat.S_IFREG:
                raise ValueError("Nonregular archive member.")
            if info.file_size != len(expected[info.filename]) or archive.read(info) != expected[info.filename]:
                raise ValueError("Package bytes differ from source.")
    return {"file": path.name, "sha256": sha(path.read_bytes()),
            "members": {name: sha(data) for name, data in sorted(expected.items())}}


def build(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    moodle = sources(root, MOODLE, "magicmoodle/", lambda n: n.endswith(".php"))
    chatgpt = sources(root, CHATGPT, "", lambda n: n in {"plugin.json", ".codex-plugin/plugin.json"}
                      or (n.startswith("skills/") and n.endswith("/SKILL.md")))
    php = moodle["magicmoodle/version.php"].decode("utf-8")
    fields = {}
    for field in ("component", "release", "version", "requires"):
        match = re.search(r"\$plugin->" + field + r"\s*=\s*(?:'([^']+)'|(\d+))\s*;", php)
        if match is None:
            raise ValueError("Missing Moodle metadata: " + field)
        fields[field] = match.group(1) or match.group(2)
    if fields["component"] != "local_magicmoodle" or not re.fullmatch(r"\d+\.\d+\.\d+", fields["release"]):
        raise ValueError("Unexpected Moodle component or release.")
    public, codex = (json.loads(chatgpt[n]) for n in ("plugin.json", ".codex-plugin/plugin.json"))
    for field in ("name", "version", "description", "repository"):
        if not public.get(field) or public[field] != codex.get(field):
            raise ValueError("Mismatched ChatGPT manifest: " + field)
    if public["name"] != "magic-moodle-course-maker-plugin" or not re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", public["version"]):
        raise ValueError("Unexpected ChatGPT package metadata.")
    if codex.get("skills") != "./skills" or "skills/moodle-course-pipeline/SKILL.md" not in chatgpt:
        raise ValueError("Missing companion skill.")
    destinations = [output / ("local_magicmoodle-" + fields["release"] + ".zip"),
                    output / ("magic-moodle-course-maker-plugin-" + public["version"] + ".zip"),
                    output / "companion-manifest.json"]
    if any(p.exists() or p.is_symlink() for p in destinations):
        raise FileExistsError("Choose a fresh companion package destination.")
    result = {
        "moodle": {**fields, **zip_package(output / ("local_magicmoodle-" + fields["release"] + ".zip"), moodle)},
        "chatgpt": {"version": public["version"], **zip_package(output / ("magic-moodle-course-maker-plugin-" + public["version"] + ".zip"), chatgpt)},
        "publication": False,
    }
    with (output / "companion-manifest.json").open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.root, args.output), indent=2))
