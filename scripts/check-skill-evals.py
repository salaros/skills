# /// script
# requires-python = ">=3.10"
# ///
"""Check that a change to a skill comes with a change to its eval cases.

A SKILL.md edit that changes behaviour and touches no case leaves the new
behaviour untested. An edit that changes no behaviour (a typo, a reworded
sentence) says so with the line `Evals: none needed` in the pull request's
description, which CI passes in as PR_BODY.

Run: uv run scripts/check-skill-evals.py [base ref, default origin/development]
"""

import os
import re
import subprocess
import sys

base = sys.argv[1] if len(sys.argv) > 1 else "origin/development"
diff = subprocess.run(
    ["git", "diff", "--name-only", f"{base}...HEAD"],
    capture_output=True, text=True,
)
if diff.returncode != 0:
    sys.exit(f"git diff against {base} failed:\n{diff.stderr}")

changed = diff.stdout.split()
skills = {path.split("/")[1] for path in changed if re.fullmatch(r"skills/[^/]+/SKILL\.md", path)}
tested = {path.split("/")[1] for path in changed if path.startswith("evals/") and path.count("/") >= 2}
untested = sorted(skills - tested)

if not untested:
    print(f"{len(skills)} changed skills, each with a changed eval case.")
elif re.search(r"^\s*evals: none needed\b", os.environ.get("PR_BODY", ""), re.I | re.M):
    print(f"No eval change for {', '.join(untested)}: the description says none is needed.")
else:
    for skill in untested:
        print(f"skills/{skill}/SKILL.md changed and nothing under evals/{skill}/ did.")
    sys.exit("Change or add a case, or put the line `Evals: none needed` in the pull request's description.")
