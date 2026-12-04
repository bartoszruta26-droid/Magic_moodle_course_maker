"""Offline educational material checks. Not a compliance certification."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from markdown_it import MarkdownIt
from .script_tools import read_text, check_links

def markdown_files(root: Path):
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Expected course directory.")
    return sorted(p for p in root.rglob("*.md") if p.is_file() and not p.is_symlink())

def check_accessibility(root: Path) -> list[dict]:
    issues = []
    parser = MarkdownIt("default", {"html": False})
    for source in markdown_files(root):
        previous = None
        for token in parser.parse(read_text(source)):
            if token.type == "heading_open":
                level = int(token.tag[1:])
                if previous is not None and level > previous + 1:
                    issues.append({"file": str(source.relative_to(root)), "line": token.map[0] + 1, "code": "heading-gap"})
                previous = level
            for child in token.children or []:
                if child.type == "image" and not child.content.strip():
                    issues.append({"file": str(source.relative_to(root)), "line": (token.map or [0])[0]+1, "code": "empty-image-alt"})
    return issues

MEDIA_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".mp3", ".wav", ".ogg", ".mp4", ".webm", ".mov", ".pdf"}

def check_media(root: Path) -> list[dict]:
    # Missing local links are checked separately; this inspects actual stored assets.
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Expected course directory.")
    issues = []
    for path in sorted(root.rglob("*")):
        if path.suffix.lower() not in MEDIA_SUFFIXES:
            continue
        if path.is_symlink():
            issues.append({"file": str(path.relative_to(root)), "code": "media-symlink"})
        elif not path.is_file() or path.stat().st_size == 0:
            issues.append({"file": str(path.relative_to(root)), "code": "empty-or-invalid-media"})
        elif path.stat().st_size > 50 * 1024 * 1024:
            issues.append({"file": str(path.relative_to(root)), "code": "large-media-review"})
    return issues

def ethics_review(root: Path) -> dict:
    """A review checklist, not an automated judgment about correctness or ethics."""
    files = markdown_files(root)
    return {"check": "ethics", "materials": [str(p.relative_to(root)) for p in files],
            "status": "manual-review-required", "manual_review_required": True,
            "criteria": ["clinical and factual accuracy", "source attribution", "privacy and consent",
                         "non-discrimination and dignity", "age suitability", "copyright and licensing"]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=["accessibility", "media", "ethics"])
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if args.check == "ethics":
        print(json.dumps(ethics_review(args.root), ensure_ascii=False, indent=2))
        return 2  # Manual review is not an automated pass.
    issues = check_accessibility(args.root) if args.check == "accessibility" else check_media(args.root)
    print(json.dumps({"check": args.check, "issues": issues, "manual_review_required": True}, ensure_ascii=False, indent=2))
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
