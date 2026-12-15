# Salaros skills

A single [Claude Code plugin](https://docs.claude.com/en/docs/claude-code/plugins), `salaros`, of small, self-contained skills. The plugin manifest is [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json) and each skill lives in `skills/<name>/SKILL.md`. The repo also carries a one-plugin [marketplace](.claude-plugin/marketplace.json) so it can be added with `/plugin marketplace add`.

## Skills

| Skill | What it does |
|-------|--------------|
| [`loose-ends`](skills/loose-ends) | Keeps a `TODO.md` ledger at the repo root, in [todo-md](https://github.com/todo-md/todo-md) format, for open questions, unverified assumptions and deliberately deferred work. Needs no issue tracker. |
| [`pdd`](skills/pdd) | Writes a Product Discovery Document: an opportunity assessment of whether an idea is worth pursuing, ending in a `Go`, `No-go` or `Parked` verdict before any BRD is written. |
| [`wsl-bash`](skills/wsl-bash) | Runs shell work through WSL2 Bash and Linux tools rather than cmd.exe or PowerShell. |
| [`edge-browser`](skills/edge-browser) | Uses Microsoft Edge (via the Claude extension) as the browser. |

## Install

Add the marketplace, from a local clone or from its Git URL, then install the plugin:

```
/plugin marketplace add <path-or-git-url>
/plugin install salaros@Salaros
```

## Contributing

- Each skill must stand on its own: never reference or defer to another skill, since the reader may not have it installed.
- If a skill depends on a tool (an MCP server, a CLI), name the tool and say what to do when it is absent.
- Quote any frontmatter value that contains `: `.
- After changing a skill or a manifest, run:

  ```
  uv run scripts/check-frontmatter.py
  claude plugin validate . --strict
  ```

## License

[MIT](LICENSE)
