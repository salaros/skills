# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Parse every SKILL.md's frontmatter with a strict YAML parser.

Claude Code tolerates some invalid frontmatter that other installers skip
(an unquoted ": " inside a value, for one), so a broken skill fails here first.
Adapted from mattpocock/skills (MIT), scripts/check-frontmatter.mjs.

Run: uv run scripts/check-frontmatter.py
"""

import re
import sys
from pathlib import Path

import yaml

root = Path(__file__).resolve().parent.parent
failures = []

skill_files = sorted((root / "skills").rglob("SKILL.md"))
if not skill_files:
    failures.append("skills/: no SKILL.md found")

for path in skill_files:
    where = path.relative_to(root).as_posix()
    match = re.match(r"^---\r?\n(.*?)\r?\n---", path.read_text(encoding="utf-8"), re.S)
    if not match:
        failures.append(f"{where}: no frontmatter block")
        continue
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        failures.append(f"{where}: {str(error).splitlines()[0]}")
        continue
    for key in ("name", "description"):
        value = data.get(key) if isinstance(data, dict) else None
        if not isinstance(value, str) or not value.strip():
            failures.append(f"{where}: missing `{key}`")
    if isinstance(data, dict) and data.get("name") != path.parent.name:
        failures.append(f"{where}: `name` does not match its folder `{path.parent.name}`")

if failures:
    print("\n".join(failures), file=sys.stderr)
    print(
        f"\n{len(failures)} SKILL.md frontmatter error(s). Quote any value containing"
        ' ": " or starting with a YAML indicator character.',
        file=sys.stderr,
    )
    sys.exit(1)

print(f"All {len(skill_files)} SKILL.md frontmatter blocks parse.")
