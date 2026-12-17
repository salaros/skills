# /// script
# requires-python = ">=3.10"
# ///
"""Keep sections that several skills carry word for word identical.

Each skill must stand on its own, so a method several skills share (the
interviewing rounds, for one) is copied into each rather than referenced.
This check fails when one copy drifts from the others, naming the copies
that differ from the most common version.

Run: uv run scripts/check-shared-sections.py
"""

import re
import sys
from collections import Counter
from pathlib import Path

# `## ` headings whose body must be the same in every skill that has one.
SHARED = ["Interviewing"]

root = Path(__file__).resolve().parent.parent
failures = []

for heading in SHARED:
    copies = {}
    for path in sorted((root / "skills").glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
        if match:
            copies[path.relative_to(root).as_posix()] = match.group(1).strip()
    if len(copies) < 2:
        continue
    common, count = Counter(copies.values()).most_common(1)[0]
    for where, body in copies.items():
        if body != common:
            failures.append(
                f"{where}: `## {heading}` differs from the copy in {count} other skill(s)"
            )
    print(f"`## {heading}`: {len(copies)} copies checked.")

if failures:
    print("\n".join(failures), file=sys.stderr)
    print("\nEdit every copy together, or none.", file=sys.stderr)
    sys.exit(1)
