"""Check that every agent manifest names the same plugin at the same version.

.claude-plugin/plugin.json is the source of truth. Claude Code and Copilot read it;
OpenAI (Codex, ChatGPT), Antigravity and Gemini CLI read their own manifests, which
must match. The two copies of the icon must match too, and
CHANGELOG.md must have a section for the version.

Run: uv run scripts/check-manifests.py
"""

import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
source = ".claude-plugin/plugin.json"
mirrors = [".codex-plugin/plugin.json", ".antigravity-plugin/plugin.json", "gemini-extension.json"]


def load(path):
    return json.loads((root / path).read_text(encoding="utf-8"))


truth = load(source)
failures = []

for path in mirrors:
    data = load(path)
    for key in ("name", "version"):
        if data.get(key) != truth.get(key):
            failures.append(f"{path}: {key} is {data.get(key)!r}, {source} has {truth.get(key)!r}")

marketplace = load(".claude-plugin/marketplace.json")
entry = marketplace["plugins"][0]
if entry.get("name") != truth["name"]:
    failures.append(f".claude-plugin/marketplace.json: plugin name is {entry.get('name')!r}, {source} has {truth['name']!r}")
if "version" in entry:
    failures.append(".claude-plugin/marketplace.json: remove `version`; it lives only in plugin.json")

# Claude's plugin directory wants its icon in .claude-plugin/; Codex reads assets/.
if (root / ".claude-plugin/icon.png").read_bytes() != (root / "assets/icon.png").read_bytes():
    failures.append(".claude-plugin/icon.png: differs from assets/icon.png; copy one over the other")

# scripts/bump-version.py dates this section; a hand-edited version would lack it.
changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
if f"\n## {truth['version']} - " not in changelog:
    failures.append(f"CHANGELOG.md: no section for {truth['version']}; release with scripts/bump-version.py")

if failures:
    print("\n".join(failures), file=sys.stderr)
    sys.exit(1)

print(f"All manifests agree: {truth['name']} {truth['version']}.")
