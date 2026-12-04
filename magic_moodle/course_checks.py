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

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=["accessibility"])
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    issues = check_accessibility(args.root)
    print(json.dumps({"check": args.check, "issues": issues, "manual_review_required": True}, ensure_ascii=False, indent=2))
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
