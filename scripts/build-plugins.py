"""Build one plugin folder and one ZIP per AI platform into dist/.

  dist/<platform>/salaros-ai-skills/               copy or install this folder
  dist/salaros-ai-skills-<version>-<platform>.zip  same files, at the ZIP's root

Each package holds the skills (with Codex's metadata in the OpenAI one only), a README cut to its intro, Skills and License, and
only the manifests that platform reads. Most are copied from this repo. Grok and
Hermes read the open Agent Plugins format (a root plugin.json), generated here
because the repo must not have one.

Run: uv run scripts/build-plugins.py
"""

import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
dist = root / "dist"

COMMON = ["skills", "README.md", "LICENSE"]
PACKAGED_README_SECTIONS = ["Skills", "License"]  # the rest is for people working in this repo
AGENT_PLUGINS = "plugin.json"  # generated, not copied
CODEX_METADATA = "/agents/openai.yaml"  # only Codex reads it

PLATFORMS = {
    "claude": [".claude-plugin/plugin.json", ".claude-plugin/icon.png"],
    "openai": [".codex-plugin/plugin.json", "assets/icon.png"],
    "copilot": [".claude-plugin/plugin.json", ".claude-plugin/icon.png"],
    "gemini-antigravity": ["gemini-extension.json", ".antigravity-plugin/plugin.json", "assets/icon-padded.png"],
    "grok": [AGENT_PLUGINS],
    "hermes": [AGENT_PLUGINS],
}


def agent_plugins_manifest(claude):
    """The Agent Plugins schema is closed: any other top-level key is invalid."""
    keys = ["name", "version", "description", "author", "homepage", "repository", "license", "keywords"]
    manifest = {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"}
    manifest.update({key: claude[key] for key in keys if key in claude})
    return (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def repo_files(paths):
    """Files under `paths`, leaving out whatever git ignores."""
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *paths],
        cwd=root, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    return sorted({name for name in listed.split("\0") if name and (root / name).is_file()})


def read(name):
    """File content, with the CRLF of a Windows checkout turned back into LF."""
    data = (root / name).read_bytes()
    return data if b"\0" in data else data.replace(b"\r\n", b"\n")


def package_readme():
    """The README's intro and PACKAGED_README_SECTIONS. Claude's plugin directory
    refuses a package whose text runs package managers or names this repo's scripts."""
    intro, *sections = re.split(r"^(?=## )", read("README.md").decode("utf-8"), flags=re.M)
    kept = [s for s in sections if s.splitlines()[0][3:] in PACKAGED_README_SECTIONS]
    if len(kept) != len(PACKAGED_README_SECTIONS):
        sys.exit(f"README.md: expected the sections {', '.join(PACKAGED_README_SECTIONS)}")
    return (intro + "".join(kept)).encode("utf-8")


def main():
    subprocess.run([sys.executable, str(root / "scripts/check-manifests.py")], check=True)
    claude = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    name, version = claude["name"], claude["version"]

    shutil.rmtree(dist, ignore_errors=True)
    for platform, own in PLATFORMS.items():
        copied = [path for path in own if path != AGENT_PLUGINS]
        files = {
            path: read(path)
            for path in repo_files(COMMON + copied)
            if platform == "openai" or not path.endswith(CODEX_METADATA)
        }
        files["README.md"] = package_readme()
        if AGENT_PLUGINS in own:
            files[AGENT_PLUGINS] = agent_plugins_manifest(claude)

        missing = [path for path in own if path not in files]
        if missing:
            sys.exit(f"{platform}: missing {', '.join(missing)}")

        archive = dist / f"{name}-{version}-{platform}.zip"
        archive.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(archive, "w") as bundle:
            for path, data in sorted(files.items()):
                target = dist / platform / name / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                # ZipInfo's fixed default date keeps the ZIP identical between builds.
                entry = zipfile.ZipInfo(path)
                entry.external_attr = 0o644 << 16
                bundle.writestr(entry, data, zipfile.ZIP_DEFLATED)
        print(f"{archive.relative_to(root).as_posix()}  ({len(files)} files)")


if __name__ == "__main__":
    main()
