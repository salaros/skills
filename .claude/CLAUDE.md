# Salaros AI skills

This repo is one plugin, `salaros-ai-skills` (display name "Salaros AI skills"). Each skill lives in `skills/<name>/SKILL.md`, exactly one level deep: Antigravity and Gemini CLI do not scan nested folders, so never group skills into subfolders.

## Manifests

- `.claude-plugin/plugin.json` is the source of truth. Claude Code, GitHub Copilot and Codex read it.
- `.claude-plugin/marketplace.json` lists that one plugin (source `./`) so the repo is its own marketplace. Never add a `version` to its entry, where it would drift.
- `.antigravity-plugin/plugin.json` (Antigravity) and `gemini-extension.json` (Gemini CLI) mirror its `name` and `version`. Change all three together.
- Never add a root `plugin.json`: Copilot, Codex and Antigravity all read one, and it would shadow the manifests above.

## Writing skills

- Each skill must stand on its own. Never reference, defer to, or tell Claude to load another skill: the reader may not have it installed, and a skill that points at a missing one leaves Claude guessing.
- If a skill depends on a tool (an MCP server, a CLI), name the tool and say what to do when it is absent.
- Frontmatter `name` must match the skill's folder. Quote a frontmatter value that contains `: ` or starts with a YAML indicator character: Claude Code tolerates it unquoted; stricter installers skip the skill.
- A section several skills share word for word (`## Interviewing` in the document skills) is copied, not referenced, so edit every copy together. `scripts/check-shared-sections.py` lists the shared headings and fails on drift.
- After changing a skill or a manifest, run all five (CI runs the first four):
  - `uv run scripts/check-frontmatter.py`
  - `uv run scripts/check-manifests.py`
  - `uv run scripts/check-shared-sections.py`
  - `uv run scripts/check-evals.py`
  - `claude plugin validate . --strict`

## Testing skills

- Each skill has eval cases in `evals/<skill>/<case>/case.yaml`, run by `claude plugin eval` (commands in the README). When a skill's behaviour changes, change or add its case, and run that skill's cases.
- Every skill keeps one case tagged `smoke`. A case that needs files gets a `fixture.sh` beside it.
- Grant no shell (Bash, PowerShell) in a case: evals refuse it on native Windows. Prefer regex, `tool_used` and `file_exists` graders, which are free, over `llm`.
