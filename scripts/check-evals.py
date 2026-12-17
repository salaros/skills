# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Check that the eval suite covers every skill and that its cases are sound.

Running the cases needs a signed-in Claude and costs usage, so CI does not run
them. This catches what can be caught for free: a skill with no case or no
`smoke` case, a folder for a skill that is gone, a clashing name, and a fixture
that is missing or fails.

Run: uv run scripts/check-evals.py
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

root = Path(__file__).resolve().parent.parent
evals = root / "evals"
skills = {path.parent.name for path in (root / "skills").glob("*/SKILL.md")}
failures = []
names = {}
smoke = set()

cases = sorted(evals.glob("*/*/case.yaml"))
for path in cases:
    where = path.relative_to(root).as_posix()
    skill, folder = path.parent.parent.name, path.parent.name
    try:
        case = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        failures.append(f"{where}: {str(error).splitlines()[0]}")
        continue
    name = case.get("name")
    if name != f"{skill}-{folder}":
        failures.append(f"{where}: `name` is {name!r}, expected {skill}-{folder}")
    if name in names:
        failures.append(f"{where}: `name` is already used by {names[name]}")
    names[name] = where
    tags = case.get("tags", [])
    if skill not in tags:
        failures.append(f"{where}: missing the `{skill}` tag")
    if "smoke" in tags:
        smoke.add(skill)
    if not case.get("graders"):
        failures.append(f"{where}: no graders")
    fixture = (case.get("context") or {}).get("scaffold_script")
    if not fixture:
        continue
    script = path.parent / fixture
    if not script.is_file():
        failures.append(f"{where}: {fixture} does not exist")
        continue
    # Feed the script on stdin: which path form bash wants differs on Windows.
    source = script.read_bytes().replace(b"\r\n", b"\n")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as workspace:
        run = subprocess.run([shutil.which("bash") or "bash", "-s"], input=source, cwd=workspace, capture_output=True)
        if run.returncode:
            failures.append(f"{where}: {fixture} exited {run.returncode}: {run.stderr.decode().strip()}")

for skill in sorted(skills - smoke):
    failures.append(f"evals/{skill}/: no case tagged `smoke`")
for folder in sorted(path.name for path in evals.iterdir() if path.is_dir() and path.name != "results"):
    if folder not in skills:
        failures.append(f"evals/{folder}/: no skill of that name")

if failures:
    print("\n".join(failures), file=sys.stderr)
    sys.exit(1)

print(f"{len(cases)} eval cases cover all {len(skills)} skills.")
