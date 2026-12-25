# /// script
# requires-python = ">=3.10"
# ///
"""Run one eval case and print Claude's final answer beside each grader's result.

`claude plugin eval` stores scores only, so a failed regex grader does not show
the text it failed on. This keeps the run's trace and prints the last message,
which is what regex graders read.

Run: uv run scripts/eval-answer.py <case name> [runs]
The name is the `name:` in the case's case.yaml. A run takes several minutes
and counts towards your usage.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent

if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and not sys.argv[2].isdigit()):
    sys.exit("usage: uv run scripts/eval-answer.py <case name> [runs]")
case = sys.argv[1]
runs = sys.argv[2] if len(sys.argv) == 3 else "1"

claude = shutil.which("claude")
if claude is None:
    sys.exit("claude is not on PATH.")

with tempfile.TemporaryDirectory() as folder:
    results = Path(folder) / "results.json"
    run = subprocess.run(
        [claude, "plugin", "eval", str(root), "--case", case, "--runs", runs,
         "--ablation", "none", "--scaffold", "--keep-temp", "--no-publish",
         "--allow-tools", "Write", "Edit", "--json", str(results)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if not results.exists():
        sys.exit(f"The eval wrote no results:\n{run.stdout}{run.stderr}")
    cases = json.loads(results.read_text(encoding="utf-8"))["cases"]

if not cases:
    sys.exit(f"No case is named {case}.")

sys.stdout.reconfigure(errors="replace")
failed = False
for found in cases:
    for number, result in enumerate(found["arms"]["with"], start=1):
        print(f"== {found['name']}, run {number}: score {result['score']:.2f}")
        for grader in result["graders"]:
            failed = failed or not grader["passed"]
            print(f"   {'pass' if grader['passed'] else 'FAIL'}  {grader['name']}")
        answer = None
        trace = Path(result.get("tracePath") or "")
        if trace.is_file():
            for line in trace.read_text(encoding="utf-8").splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") != "assistant":
                    continue
                for block in (event.get("message") or {}).get("content", []):
                    if block.get("type") == "text":
                        answer = block["text"]
        print(answer if answer is not None else "(the trace holds no answer)")
        print()

sys.exit(1 if failed else 0)
