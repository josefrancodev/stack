# What's inside

Every skill and agent in jfstack, with what it does. To hand over work, start with the commands in [how to use](how-to-use.md).

## Skills

| Skill | What it does |
| :--- | :--- |
| [`architecture-fsd`](../skills/architecture-fsd/SKILL.md) | Structures a frontend with Feature-Sliced Design: layers, slices, segments and the import rule |
| [`architecture-icm`](../skills/architecture-icm/SKILL.md) | Structures a simple AI workflow as a folder of numbered stages that a person reviews |
| [`ask`](../skills/ask/SKILL.md) | Answers a question about the code from what the repository shows, and changes nothing. Only you can call it |
| [`branding-jf`](../skills/branding-jf/SKILL.md) | Applies my brand and design system to anything built for a josefranco.dev site |
| [`do`](../skills/do/SKILL.md) | Carries out a piece of work as one flow: reads the rules, plans, routes each part, verifies and reports. Only you can call it |
| [`guidelines`](../skills/guidelines/SKILL.md) | Indexes the guidelines, the consistent practices, and says which `guidelines-*` skill to load for the work |
| [`guidelines-ai-skills`](../skills/guidelines-ai-skills/SKILL.md) | Applies the guidelines for choosing and installing agent skills: official ones for a repository's technologies first, each confirmed by you |
| [`guidelines-code`](../skills/guidelines-code/SKILL.md) | Applies coding guidelines that hold in any language, one file per guideline, and says which to read for the code in hand |
| [`guidelines-git`](../skills/guidelines-git/SKILL.md) | Applies Git conventions: trunk-based branches, Conventional Commits and rebase-first merging |
| [`guidelines-writing`](../skills/guidelines-writing/SKILL.md) | Writes plain, specific prose without the usual AI tells |
| [`polish-open-source`](../skills/polish-open-source/SKILL.md) | Audits a repository before it goes public, and proposes fixes for its README, licence and documents |
| [`principles`](../skills/principles/SKILL.md) | Indexes the principles, the broad values that guide judgement where nothing more specific applies |
| [`principles-autonomy`](../skills/principles-autonomy/SKILL.md) | States the principle that the human must never be the bottleneck: decide and carry on with reversible work, and ask first only before an irreversible action |
| [`principles-consistency`](../skills/principles-consistency/SKILL.md) | States the principle that work should match what already exists instead of opening an exception |
| [`principles-root-cause`](../skills/principles-root-cause/SKILL.md) | States the principle that a problem is fixed at its root cause, found by reproducing it and asking why, and not at its symptom |
| [`principles-simplicity`](../skills/principles-simplicity/SKILL.md) | States the principle that the simplest solution that meets the need is the right one, and that added complexity is a trade-off to name |
| [`principles-verification`](../skills/principles-verification/SKILL.md) | States the principle that work is verified and every conclusion has proof: cached output, "it compiles" and self-reports don't count |
| [`r-u-serious`](../skills/r-u-serious/SKILL.md) | Makes an agent that has gone off the rails stop, retrace its steps and propose the simplest fix. Only you can call it |
| [`reflect`](../skills/reflect/SKILL.md) | Reflects on the session and writes what it taught into the repository's existing skills, agents and instruction files. It asks before it creates a new one. Only you can call it |
| [`rules`](../skills/rules/SKILL.md) | Indexes the rules, the non-negotiables that work must never break |
| [`rules-follow-architecture`](../skills/rules-follow-architecture/SKILL.md) | States the rule that when the repository has an architecture, the work must follow it |
| [`rules-irreversible-actions`](../skills/rules-irreversible-actions/SKILL.md) | States the rule that an irreversible action, such as a force-push, deleting data or sending a message, needs your yes first |
| [`setup-agents-md`](../skills/setup-agents-md/SKILL.md) | Proposes a short `AGENTS.md` from a template and from evidence in the repository |
| [`setup-file-structure`](../skills/setup-file-structure/SKILL.md) | Scaffolds a repository's folders and root files with a script, as a monorepo or a single project |

## Agents

| Agent | What it does |
| :--- | :--- |
| [`reviewer`](../agents/reviewer.md) | Reviews the current changes, or the whole codebase, against the repository's own rules, and returns prioritised findings to choose from |

## Repository layout

```text
skills/
├── skills/<name>/SKILL.md   # One folder per skill
├── agents/<name>.md         # One file per agent
├── templates/               # Starting points, never installed
├── docs/                    # How to install, how to use the commands, and the list of skills and agents
├── scripts/                 # The validator and the link script
├── .claude-plugin/          # Plugin files, read by Claude Code and Codex
├── .claude/skills, agents   # Links to skills/ and agents/, for Claude Code working in this repository
└── .agents/skills           # Link to skills/, for other agents working in this repository
```
