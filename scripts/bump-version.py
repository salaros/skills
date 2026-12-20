"""Release a new version: write it to every manifest and date the changelog.

  uv run scripts/bump-version.py patch|minor|major
  uv run scripts/bump-version.py 3.0.0

Moves what is under `## Unreleased` in CHANGELOG.md to a section for the new
version, so write the entries there first. Once the commit reaches the
development branch, CI publishes the Claude package, tags the commit and
creates the GitHub release.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent.parent
MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".antigravity-plugin/plugin.json",
    "gemini-extension.json",
]
PARTS = ["major", "minor", "patch"]


def next_version(current, wanted):
    numbers = [int(part) for part in current.split(".")]
    if wanted in PARTS:
        at = PARTS.index(wanted)
        return ".".join(str(n) for n in numbers[:at] + [numbers[at] + 1] + [0] * (2 - at))
    if not re.fullmatch(r"\d+\.\d+\.\d+", wanted):
        sys.exit(f"{wanted!r} is not major, minor, patch or a version such as 3.0.0")
    if [int(part) for part in wanted.split(".")] <= numbers:
        sys.exit(f"{wanted} is not higher than {current}")
    return wanted


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    first = root / MANIFESTS[0]
    current = json.loads(first.read_text(encoding="utf-8"))["version"]
    version = next_version(current, sys.argv[1])

    changelog = root / "CHANGELOG.md"
    text = changelog.read_bytes().decode("utf-8")
    unreleased = re.search(r"^## Unreleased\r?\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not unreleased or not unreleased.group(1).strip():
        sys.exit("CHANGELOG.md: write the release's entries under `## Unreleased` first")
    newline = "\r\n" if "\r\n" in text else "\n"
    heading = f"## Unreleased{newline}{newline}## {version} - {date.today().isoformat()}"
    text = text.replace(unreleased.group(0).split(newline)[0], heading, 1)
    changelog.write_bytes(text.encode("utf-8"))

    # Rewrite only the version line, to keep each file's key order and formatting.
    for name in MANIFESTS:
        path = root / name
        source = path.read_bytes().decode("utf-8")
        changed, count = re.subn(r'("version":\s*")[^"]+(")', rf"\g<1>{version}\g<2>", source)
        if count != 1:
            sys.exit(f"{name}: expected one `version`, found {count}")
        path.write_bytes(changed.encode("utf-8"))

    print(f"{current} -> {version}. Commit it; CI releases it from the development branch.")


if __name__ == "__main__":
    main()
