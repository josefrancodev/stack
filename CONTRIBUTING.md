# Contributing

This is a personal stack, so it reflects one person's preferences. Fixes are welcome. For anything larger, please open an issue first, or fork it and make it yours.

You need [Node.js](https://nodejs.org/) 24 or later and [pnpm](https://pnpm.io/). There is nothing to install or build.

## Add a skill

1. Copy `templates/skill/` to `skills/<name>/`. Use lowercase letters, digits and single hyphens in the name.
2. Set `name` in `SKILL.md` to the folder's name.
3. Write the `description`. Agents read only this when they decide whether to use the skill, so say what it does and when to use it.
4. Write the instructions. Keep `SKILL.md` under 500 lines, and move detail that isn't always needed to `references/`. Scripts go in `scripts/`, and templates and other files in `assets/`.
5. Run `pnpm run validate`.
6. Try it in at least two agents. For Claude Code, run `claude --plugin-dir .` from this folder. OpenCode, Codex and Cursor look in `.agents/skills`, which points to `skills/`.

Keep skills portable: the rules are in [AGENTS.md](AGENTS.md#rules).

## Add an agent

First check that it shouldn't be a skill. An agent is worth adding when the work needs its own context, not only a different tone.

1. Copy `templates/agent.md` to `agents/<name>.md`, and set `name` to the file's name.
2. Write the `description`. The main agent reads it when it decides whether to hand over a task.
3. Keep `mode: subagent`. OpenCode needs it, and Claude Code ignores it.
4. Write the prompt. The agent doesn't see the earlier conversation, and only its final report goes back, so say what it must return.
5. Run `pnpm run validate` and `claude plugin validate .`.
6. Try it. For Claude Code, run `claude --plugin-dir .` from this folder. For OpenCode and Cursor, link it first with `pnpm run link`.

## Support another tool

Check first whether the tool already reads `AGENTS.md` and `.agents/skills`, because many do. If it doesn't, add a pointer to the existing files and never a second copy of them.

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), such as `feat(skills): add release-notes`.

Every commit on `main` reaches people as an update, because there are no version numbers. Add `!` when you remove or rename a skill or agent, or change what it does: `feat(skills)!: rename release-notes to changelog`.
