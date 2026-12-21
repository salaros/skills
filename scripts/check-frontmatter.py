# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Parse every SKILL.md's frontmatter with a strict YAML parser.

Claude Code tolerates some invalid frontmatter that other installers skip
(an unquoted ": " inside a value, for one), so a broken skill fails here
first. It also holds `name` and `description` to the Agent Skills spec's
limits, and the invocation switches to true or false.

Each skill also has an `agents/openai.yaml`, Codex's metadata. A skill is
user-invoked in Claude Code (`disable-model-invocation: true`) and in Codex
(`policy.allow_implicit_invocation: false`) or in neither. A relative link
in a SKILL.md must point at a file in the skill's folder.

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

    # A template or reference a skill keeps beside its SKILL.md must be there.
    for target in re.findall(r"\]\((?![a-z]+:|#)([^)#\s]+)", path.read_text(encoding="utf-8")):
        if not (path.parent / target).is_file():
            failures.append(f"{where}: links to `{target}`, which does not exist")

    codex_path = path.parent / "agents/openai.yaml"
    codex_where = codex_path.relative_to(root).as_posix()
    try:
        codex = yaml.safe_load(codex_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        failures.append(f"{codex_where}: missing")
        continue
    except yaml.YAMLError as error:
        failures.append(f"{codex_where}: {str(error).splitlines()[0]}")
        continue
    codex = codex if isinstance(codex, dict) else {}
    interface = codex.get("interface") or {}
    for key in ("display_name", "short_description"):
        if not isinstance(interface.get(key), str) or not interface[key].strip():
            failures.append(f"{codex_where}: missing `interface.{key}`")
    user_invoked = data.get("disable-model-invocation") is True
    codex_user_invoked = (codex.get("policy") or {}).get("allow_implicit_invocation") is False
    if user_invoked != codex_user_invoked:
        failures.append(
            f"{codex_where}: `policy.allow_implicit_invocation: false` must be set exactly when"
            " SKILL.md has `disable-model-invocation: true`"
        )

if failures:
    print("\n".join(failures), file=sys.stderr)
    print(
        f"\n{len(failures)} SKILL.md frontmatter error(s). A YAML parse error usually"
        ' means a value containing ": " or starting with an indicator needs quotes.',
        file=sys.stderr,
    )
    sys.exit(1)

print(f"All {len(skill_files)} SKILL.md frontmatter blocks parse.")
