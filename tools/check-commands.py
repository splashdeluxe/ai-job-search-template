#!/usr/bin/env python3
"""Check that commands/ and the README command table list the same commands.

Usage:
    python3 tools/check-commands.py [repo-root]

Every file in commands/ must appear as a `/name` row in the README command
table, and every `/name` row in the table must have a file. Exits 1 and
prints the mismatches when the two drift apart, which is how the
/talent-pool command spent weeks as a file nobody could discover.
"""

import re
import sys
from pathlib import Path


def command_files(root: Path) -> set:
    return {p.stem for p in (root / "commands").glob("*.md")}


def readme_commands(root: Path) -> set:
    text = (root / "README.md").read_text(encoding="utf-8")
    return set(re.findall(r"^\| `(/[\w-]+)` \|", text, flags=re.M)) 


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    files = command_files(root)
    listed = {name[1:] for name in readme_commands(root)}
    problems = [f"commands/{name}.md is not in the README table" for name in sorted(files - listed)]
    problems += [f"README lists /{name} but commands/{name}.md does not exist" for name in sorted(listed - files)]
    if problems:
        print("\n".join(problems))
        return 1
    print(f"OK: {len(files)} commands, README table and commands/ agree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
