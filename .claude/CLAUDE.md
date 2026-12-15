# Salaros plugin

This repo is one plugin, `salaros`: its manifest is `.claude-plugin/plugin.json` and each skill lives in `skills/<name>/SKILL.md`. `.claude-plugin/marketplace.json` lists that single plugin (source `./`) so the repo can be added as a marketplace.

The plugin's `version` lives only in `plugin.json`; installed users get an update when it changes. Never add a `version` to the marketplace entry, where it would drift.

## Writing skills

- Each skill must stand on its own. Never reference, defer to, or tell Claude to load another skill: the reader may not have it installed, and a skill that points at a missing one leaves Claude guessing.
- If a skill depends on a tool (an MCP server, a CLI), name the tool and say what to do when it is absent.
- Quote a frontmatter value that contains `: ` or starts with a YAML indicator character. Claude Code tolerates it unquoted; stricter installers skip the skill.
- After changing a skill or a manifest, run both:
  - `uv run scripts/check-frontmatter.py` (CI runs it too)
  - `claude plugin validate . --strict`
