# jfstack

José Franco's personal stack: skills and agents, written once in portable formats and shared across agentic tools.

## Structure

- `skills/<name>/SKILL.md`: the skills, in the [Agent Skills](https://agentskills.io/specification) format. This is the only copy.
- `agents/<name>.md`: agents with their own role and context. There is no standard for these, so they use only what the tools share.
- `templates/`: the starting points for a new skill or agent. They are never installed.
- `docs/`: guides for people who use the stack: how to install it in each tool, how to use the `do` and `ask` commands, and the list of every skill and agent. Add a new skill or agent to `docs/whats-inside.md`, and a command that only the user may start to `docs/how-to-use.md` as well. Draw diagrams in Mermaid, in the Markdown file.
- `.claude-plugin/`: makes the repository a plugin, and the marketplace that lists it. Codex reads the same files, so it needs none of its own.
- `.claude/settings.json`: enables the skill-creator plugin for this repository in Claude Code.
- `.claude/skills` and `.claude/agents`: symlinks to `skills/` and `agents/`, so Claude Code uses them while working here.
- `.agents/skills`: a symlink to `skills/`, so agents find the skills while working here.
- `scripts/`: TypeScript that Node runs directly, with no dependencies and no build step.

## Commands

- `pnpm run validate`: check the skills, the agents and the links in every Markdown file. Run it after any change.
- `pnpm run link --dry-run`: show what would be linked into the home folder.
- `claude plugin validate .`: check the Claude Code manifests. Run it after changing `.claude-plugin/` or `agents/`. Two warnings are expected, so don't use `--strict`: the plugin has no version, so that every commit counts as an update, and `CLAUDE.md` is for working here, not part of the plugin.

Don't run `pnpm run link` without `--dry-run` unless the user asks, because it changes their home folder.

## Rules

- **Stay portable.** A skill must work in any agent. Use only the frontmatter fields in the specification, and no syntax that a single tool expands, such as `$ARGUMENTS`. Describe an action ("search the code") instead of naming one tool's command for it. There are two exceptions, which Claude Code enforces and other tools ignore. `disable-model-invocation: true` is for a skill that only the user may start, so the description must say the same. `user-invocable: false` is for a skill that only an agent or a flow loads, such as an index, a rule, a guideline or a principle: it keeps the skill out of the user's command menu.
- **Use skill-creator for skills.** To create or change a skill, use the skill-creator skill if you have it, and start from `templates/skill/SKILL.md`. Then run `pnpm run validate`. If the validator rejects something that skill-creator added, such as a Claude-only field, fix the skill and leave the validator alone.
- **Name a skill `<topic>-<id>`.** The topic comes first, so related skills sort together: `guidelines-git`, `architecture-fsd`, `branding-jf`. Reuse an existing topic before adding one. Two kinds of skill take a bare name. A topic's index is the topic alone, such as `guidelines`: it lists the `guidelines-*` skills and says when to load each, so add a new skill to its topic's index if it has one. A command that only the user may start is a bare verb, such as `ask` or `do`.
- **Keep rules and principles short.** A flow may load every `rules-*` and `principles-*` skill at once, so each one is a statement and a few bullets, with no examples or reference files. A `guidelines-*` skill loads only for its own kind of work, so it can be longer.
- **Prefer a skill to an agent.** A skill says how to do a task. An agent says who does it, and is only worth adding when the work needs its own context, such as a review by someone who didn't write the code. Keep agents short, and put reusable know-how in skills.
- **Keep agents portable too.** Use only `name`, `description` and `mode: subagent` in the frontmatter. Models and tool permissions differ by tool, so a limit such as "don't edit files" is a request in the prompt and isn't enforced.
- **Keep one copy.** Support for a tool points to `skills/` or `agents/`, and never duplicates them.
- **Keep them self-contained.** A skill or agent can be installed on its own, so a skill can't link to files outside its folder, and an agent can't link to any file.
- **Keep it public.** Never add secrets, private project details or personal data.
- **Add no versions.** `main` is the release. Don't put a version in `plugin.json`, `marketplace.json` or a skill: with one, Claude Code users get nothing new until it changes.
- **Add no dependencies** to the scripts without asking.

To add one, follow CONTRIBUTING.md: [a skill](CONTRIBUTING.md#add-a-skill) or [an agent](CONTRIBUTING.md#add-an-agent).

## Style

- Write plain, short sentences, with British spelling and sentence case headings.
- Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).
