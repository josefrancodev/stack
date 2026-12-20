# Contributing

This is a personal stack, so it reflects one person's preferences. Fixes are welcome. For anything larger, please open an issue first, or fork it and make it yours.

You need [Node.js](https://nodejs.org/) 24 or later and [pnpm](https://pnpm.io/). There is nothing to install or build. To test the `setup-file-structure` skill, you also need [Python](https://www.python.org/) 3.8 or later.

## Add a skill

Skills follow the [Agent Skills specification](https://agentskills.io/specification) and Anthropic's [best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). The template already has the right shape.

1. Start with the skill-creator skill, and tell it to begin from `templates/skill/SKILL.md` and to save the skill in `skills/<name>/`. In Claude Code, this repository enables it. If it isn't loaded, install it from `/plugin`. If your tool doesn't have it, copy `templates/skill/` to `skills/<name>/` by hand.
2. Name the folder in lowercase letters, digits and single hyphens, and set `name` to match. Say what the skill does (`reviewing-code`, `add-standard`), and avoid vague names such as `helper` or `utils`.
3. Write the `description` in the third person: what the skill does, then "Use when…", with the words a user would type. Agents read only this when they decide whether to use the skill. Keep it to two sentences, under about 300 characters: every description is loaded into every session. A command that only the user may start has one sentence on what it does, then the same two as `ask`: "Use only when the user asks for it by name. Never use it on your own."
4. Write the body, following the checklist below.
5. Write at least three test prompts in the skill's `evals/evals.json`, and compare the results with and without the skill. skill-creator can write and run them. Its test runs go to `skills/<name>-workspace/`, which Git ignores. If the skill changes the repository or acts on the session so far, test it with a subagent in its own worktree, and describe the earlier session in the subagent's brief, so that a test run can't edit your working copy.
6. Run `pnpm run validate`.
7. Try it in at least two tools. Claude Code finds it in `.claude/skills`, which points to `skills/`, when you work in this folder. OpenCode, Codex and Cursor look in `.agents/skills`, which points to `skills/`.

### Checklist

- **Be brief.** Add only what the agent wouldn't already know, and keep `SKILL.md` under 500 lines.
- **Match detail to risk.** Give exact commands where a mistake is costly, and leave room for judgement elsewhere.
- **Give one default**, not a menu of options. Explain why a rule exists.
- **Add a feedback loop** to work that must be right: validate, fix and repeat.
- **Split out detail** that isn't always needed into `references/`. Link each file straight from `SKILL.md`, and say when to read it. Scripts go in `scripts/`, and templates in `assets/`.
- **Use one term** for each concept, and forward slashes in paths.
- **Leave out anything that will date**, such as "until next month".
- **Make scripts self-reliant.** They handle their own errors, explain what went wrong, never wait for input, and have no unexplained constants.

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
