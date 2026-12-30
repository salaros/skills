# Changelog

What changed in each release of `salaros-ai-skills`. Releases before 2.5.0 are in the git history.

## Unreleased

## 2.6.4 - 2026-12-30

- `wsl-bash` runs a longer script from its own folder with `wsl.exe --cd`, from every shell. The old form nested one Bash call in another, which Claude's plugin directory can read as a command that downloads code and runs it. The `curl` row of its Tools table, which reads the same way, is now a sentence.
- `wsl-bash` says in its description that it also covers a one-liner the user only asks to see.
- Evals: a `wsl-bash` case for running a script file.

## 2.6.3 - 2026-12-30

- `council` keeps every seat on the harness's own model. It no longer runs other vendors' command-line agents: asked for their models, it prints the prompt for you to take there, and an answer you paste back takes that seat.
- `pr-sweep` no longer offers to add a permission rule when the harness refuses a merge. It gives you the command to run and goes on with the next pull request.
- Evals: a case for each of the two.

## 2.6.2 - 2026-12-28

- `pr-sweep` marks every finding as blocking or optional, opens each review with "ready to merge" or "not ready", and fixes only what blocks. Optional findings are left in the report for you to pick from. It was told to look for a finding before concluding there is none, and to fix them all, so a sound pull request could collect changes nobody asked for.
- Evals: three `pr-sweep` cases, on a sound pull request, on repo rules that nothing links to and on which findings get fixed. Thirteen cases that passed without the plugin are reworded, and five are dropped.

## 2.6.1 - 2026-12-26

- `wsl-bash` no longer offers to install a tool that the WSL distro lacks: it does the job with the Windows equivalent, says so, and tells the user that the distro's package manager can add the tool. Claude's plugin directory refused the version that carried the install command.

## 2.6.0 - 2026-12-26

- New skill `council`: puts a decision to three independent voices picked by the kind of decision, one of them always a Dissenter, has a fourth review their answers blind, and gives a verdict that names the strongest dissent, a tripwire and one first step. On request, seats run on other providers' models.
- Evals: two `council` cases, for the seats of an engineering decision and of a pricing one.

## 2.5.3 - 2026-12-25

- `pr-sweep` takes several modes written as a sentence (`review, fix and then merge`) as the furthest of them. Only `land` beside another mode is still refused.
- `scripts/eval-answer.py` runs one eval case and prints the answer its graders read.
- CI fails a pull request that changes a `SKILL.md` and none of that skill's eval cases, unless its description says `Evals: none needed`.
- The release job reads the marketplace repository to sync from a secret, `MARKETPLACE_SYNC_REPO`, where it read a variable: the log printed the variable's value.
- Evals: two new `wsl-bash` cases, for `rsync -a` falling back to `robocopy /E` and for `make`, which has no Windows equivalent.
- `pr-sweep` has a fresh reviewer read its own fixes, and only them, before it pushes them, when they change more than wording. The skill only implied that review before, so a long session could merge fixes that nobody had read.

## 2.5.2 - 2026-12-24

- `pr-sweep` reviews on a third axis, Correctness: it reads every hunk, removed line and changed function's callers for defects, and checks the pull request's own claims about behaviour.
- `pr-sweep` takes `--repo owner/name` to sweep another repository's pull requests, and its refusals name the repository the arguments were checked against.
- `pr-sweep` no longer asks about a merge permission rule before the sweep: it runs the merge and offers the rule only if the harness refuses it.
- `wsl-bash` covers a tool that the WSL distro lacks too: it checks with `command -v` inside WSL, offers the install command and runs it only on the user's yes, and otherwise falls back to the PowerShell equivalent and says so.
- `wsl-bash` updates the package lists before the install it offers, which failed on a new distro, names `robocopy /E` as the fallback for `rsync -a`, falls back to a Windows equivalent the Tools table does not list, and asks the user when a tool such as `make` has none.
- `brd`, `pdd`, `rfc`, `spec` and `trd` show an argument hint after their command.
- Evals: six new cases (revising an agreed BRD and TRD in place, an RFC debate without sub-agents, a notes dump split into two interview records, a lockfile conflict with no tool to regenerate it, a tool missing from WSL); the fixtures of the three cases where the agent decides where `TODO.md` goes start their own repository; `pdd-interviews-first` is graded by regex.
- The document skills, `discovery-interviews`, `loose-ends`, `edge-browser` and `wsl-bash` say each rule once, and every Hand off step has a completion criterion.
- `trd` and `spec` set `Status` to `Agreed` only once the user says the document is agreed.
- `loose-ends` no longer sends `TODO.md` to a home folder kept under git: there it finds the project's root by its markers.
- `resolving-merge-conflicts` says what to do with a check that cannot run or that was already failing: name it in the commit body and to the user.
- `pdd` puts the verdict to the user in plain text where the harness has no question tool.

## 2.5.1 - 2026-12-21

- The document skills and `discovery-interviews` keep their templates in files beside `SKILL.md`, read only when a document is written.

## 2.5.0 - 2026-12-20

- `brd`, `pdd`, `rfc`, `spec` and `trd` are now user-invoked in Codex as well as in Claude Code: the agent no longer starts them on its own.
- Every skill has a display name and a short description in Codex's skill picker.
