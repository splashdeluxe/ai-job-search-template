#!/usr/bin/env python3
"""Check that relative links in the repo's markdown files point at real files.

The template is a set of markdown files that reference each other constantly
(README -> commands, commands -> standards, examples -> the core files). A
renamed or deleted file silently breaks those references, and readers only
find out when a link 404s. This script walks every .md file, extracts
relative link and image targets, and fails if any target does not exist.

External URLs (http, https, mailto), in-page anchors and site-absolute
paths are ignored: they cannot be verified from the repo alone.

Usage: python3 tools/check-links.py [root]   (default root: repo root)
Exit code 0 when every relative target exists, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_RE = re.compile(r"(?:href|src)=\"([^\"]+)\"")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "#", "/")


def targets(text: str):
    raws = [m.group(1) for m in LINK_RE.finditer(text)]
    raws += [m.group(1) for m in HTML_RE.finditer(text)]
    for raw in raws:
        raw = raw.strip("<>")
        if raw.startswith(SKIP_PREFIXES):
            continue
        path = raw.split("#", 1)[0]
        if path:
            yield path


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    broken = []
    checked = 0
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.parts:
            continue
        for target in targets(md.read_text(encoding="utf-8")):
            checked += 1
            if not (md.parent / target).resolve().exists():
                broken.append(f"{md.relative_to(root)}: -> {target}")
    if broken:
        print(f"{len(broken)} broken relative link(s):")
        for line in broken:
            print(" ", line)
        return 1
    print(f"OK: {checked} relative links checked, none broken.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
