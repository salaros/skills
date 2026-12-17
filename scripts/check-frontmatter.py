# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Parse every SKILL.md's frontmatter with a strict YAML parser.

Claude Code tolerates some invalid frontmatter that other installers skip
(an unquoted ": " inside a value, for one), so a broken skill fails here
first. It also holds `name` and `description` to the Agent Skills spec's
limits, and the invocation switches to true or false.
Adapted from mattpocock/skills (MIT), scripts/check-frontmatter.mjs.

Run: uv run scripts/check-frontmatter.py
"""

import re
import sys
from pathlib import Path

import yaml

root = Path(__file__).resolve().parent.parent
NAME = re.compile(r"(?=.{1,64}$)[a-z0-9]+(?:-[a-z0-9]+)*")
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
    if not isinstance(data, dict):
        continue
    name, description = data.get("name"), data.get("description")
    if name != path.parent.name:
        failures.append(f"{where}: `name` does not match its folder `{path.parent.name}`")
    # Limits from the Agent Skills spec (agentskills.io/specification).
    if isinstance(name, str) and not NAME.fullmatch(name):
        failures.append(f"{where}: `name` must be 1-64 lowercase letters, digits and single hyphens")
    if isinstance(description, str) and len(description) > 1024:
        failures.append(f"{where}: `description` is {len(description)} characters; the limit is 1024")
    for key in ("disable-model-invocation", "user-invocable"):
        if key in data and not isinstance(data[key], bool):
            failures.append(f"{where}: `{key}` must be true or false, not {data[key]!r}")
    # Unquoted, a hint like [review|fix] parses as a YAML list, not the text shown.
    if "argument-hint" in data and not isinstance(data["argument-hint"], str):
        failures.append(f"{where}: `argument-hint` must be a quoted string, not {data['argument-hint']!r}")

if failures:
    print("\n".join(failures), file=sys.stderr)
    print(
        f"\n{len(failures)} SKILL.md frontmatter error(s). A YAML parse error usually"
        ' means a value containing ": " or starting with an indicator needs quotes.',
        file=sys.stderr,
    )
    sys.exit(1)

print(f"All {len(skill_files)} SKILL.md frontmatter blocks parse.")
