<div align="center">

# jfstack

**The skills and agents I give to my coding agents.**<br>
Written once, in portable formats. Plug them into the tool you already use.

[![CI](https://github.com/josefrancodev/stack/actions/workflows/ci.yml/badge.svg)](https://github.com/josefrancodev/stack/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)

[Install](#install) · [How to use](docs/how-to-use.md) · [What's inside](#whats-inside) · [Use it from a clone](#use-it-from-a-clone) · [Contributing](#contributing)

</div>

---

## Install

| Tool | How | Skills | Agents | Updates |
| :--- | :--- | :---: | :---: | :--- |
| [**Claude Code**](#claude-code) | Plugin | ✅ | ✅ | Automatic, once you turn them on |
| [**Codex**](#codex) | Plugin | ✅ | – | Automatic, when Codex starts |
| [**OpenCode**](#opencode) | `skills` CLI | ✅ | [From a clone](#use-it-from-a-clone) | One command |
| [**Cursor and others**](#cursor-and-other-tools) | `skills` CLI | ✅ | [Cursor, from a clone](#use-it-from-a-clone) | One command |

### Claude Code

Run these inside Claude Code:

```text
/plugin marketplace add josefrancodev/stack
/plugin install jfstack@josefrancodev
```

Skills and agents are named after the plugin, as in `/jfstack:<skill>`.

<details>
<summary><b>Update</b></summary>
<br>

For automatic updates, run `/plugin`, open the **Marketplaces** tab, select `josefrancodev` and turn on auto-update.

To update by hand, run these in your terminal, then restart Claude Code:

```bash
claude plugin marketplace update josefrancodev
claude plugin update jfstack@josefrancodev
```

</details>

<details>
<summary><b>Uninstall</b></summary>
<br>

```bash
claude plugin uninstall jfstack@josefrancodev
claude plugin marketplace remove josefrancodev
```

</details>

### Codex

Run these in your terminal:

```bash
codex plugin marketplace add josefrancodev/stack
codex plugin add jfstack@josefrancodev
```

You get the skills. Codex needs agents in another format, so they aren't included for now.

<details>
<summary><b>Update</b></summary>
<br>

Codex checks for updates when it starts. To update straight away:

```bash
codex plugin marketplace upgrade josefrancodev
```

</details>

<details>
<summary><b>Uninstall</b></summary>
<br>

```bash
codex plugin remove jfstack@josefrancodev
codex plugin marketplace remove josefrancodev
```

</details>

### OpenCode

Use the [`skills` CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add josefrancodev/stack --global --agent opencode
```

This installs the skills for all your projects. Leave out `--global` to install them only in the current one. For the agents too, [use a clone](#use-it-from-a-clone).

<details>
<summary><b>Update</b></summary>
<br>

```bash
npx skills update --global --discover
```

`--discover` also adds skills that are new since you installed.

</details>

<details>
<summary><b>Uninstall</b></summary>
<br>

```bash
npx skills remove --global
```

Then choose the skills to remove.

</details>

### Cursor and other tools

The same CLI supports [many more tools](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Change the name after `--agent`:

```bash
npx skills add josefrancodev/stack --global --agent cursor
```

> [!TIP]
> Pick one way to install for each tool, so that it doesn't find the same skill twice. The `skills` CLI sends anonymous usage data unless you set `DISABLE_TELEMETRY=1`.

## What's inside

| Folder | What it holds | Format |
| :--- | :--- | :--- |
| [`skills/`](skills/) | How to do a task, loaded only when it's needed | [Agent Skills](https://agentskills.io/specification) |
| [`agents/`](agents/) | Roles that work in their own context, such as a reviewer | Markdown, with only the fields that tools share |
| [`templates/`](templates/) | Starting points for a new skill or agent | Markdown |

To hand over a piece of work or a question, start with the `do` and `ask` commands: [how to use](docs/how-to-use.md) explains both, with a diagram of the flow.

### Skills

| Skill | What it does |
| :--- | :--- |
| [`architecture-fsd`](skills/architecture-fsd/SKILL.md) | Structures a frontend with Feature-Sliced Design: layers, slices, segments and the import rule |
| [`architecture-icm`](skills/architecture-icm/SKILL.md) | Structures a simple AI workflow as a folder of numbered stages that a person reviews |
| [`ask`](skills/ask/SKILL.md) | Answers a question about the code from what the repository shows, and changes nothing. Only you can call it |
| [`branding-jf`](skills/branding-jf/SKILL.md) | Applies my brand and design system to anything built for a josefranco.dev site |
| [`do`](skills/do/SKILL.md) | Carries out a piece of work as one flow: reads the rules, plans, routes each part, verifies and reports. Only you can call it |
| [`guidelines`](skills/guidelines/SKILL.md) | Indexes the guidelines, the consistent practices, and says which `guidelines-*` skill to load for the work |
| [`guidelines-ai-skills`](skills/guidelines-ai-skills/SKILL.md) | Applies the guidelines for choosing and installing agent skills: official ones for a repository's technologies first, each confirmed by you |
| [`guidelines-code`](skills/guidelines-code/SKILL.md) | Applies coding guidelines that hold in any language, one file per guideline, and says which to read for the code in hand |
| [`guidelines-git`](skills/guidelines-git/SKILL.md) | Applies Git conventions: trunk-based branches, Conventional Commits and rebase-first merging |
| [`guidelines-writing`](skills/guidelines-writing/SKILL.md) | Writes plain, specific prose without the usual AI tells |
| [`polish-open-source`](skills/polish-open-source/SKILL.md) | Audits a repository before it goes public, and proposes fixes for its README, licence and documents |
| [`principles`](skills/principles/SKILL.md) | Indexes the principles, the broad values that guide judgement where nothing more specific applies |
| [`principles-autonomy`](skills/principles-autonomy/SKILL.md) | States the principle that the human must never be the bottleneck: decide and carry on with reversible work, and ask first only before an irreversible action |
| [`principles-consistency`](skills/principles-consistency/SKILL.md) | States the principle that work should match what already exists instead of opening an exception |
| [`principles-root-cause`](skills/principles-root-cause/SKILL.md) | States the principle that a problem is fixed at its root cause, found by reproducing it and asking why, and not at its symptom |
| [`principles-simplicity`](skills/principles-simplicity/SKILL.md) | States the principle that the simplest solution that meets the need is the right one, and that added complexity is a trade-off to name |
| [`principles-verification`](skills/principles-verification/SKILL.md) | States the principle that work is verified and every conclusion has proof: cached output, "it compiles" and self-reports don't count |
| [`r-u-serious`](skills/r-u-serious/SKILL.md) | Makes an agent that has gone off the rails stop, retrace its steps and propose the simplest fix. Only you can call it |
| [`rules`](skills/rules/SKILL.md) | Indexes the rules, the non-negotiables that work must never break |
| [`rules-follow-architecture`](skills/rules-follow-architecture/SKILL.md) | States the rule that when the repository has an architecture, the work must follow it |
| [`rules-irreversible-actions`](skills/rules-irreversible-actions/SKILL.md) | States the rule that an irreversible action, such as a force-push, deleting data or sending a message, needs your yes first |
| [`setup-agents-md`](skills/setup-agents-md/SKILL.md) | Proposes a short `AGENTS.md` from a template and from evidence in the repository |
| [`setup-file-structure`](skills/setup-file-structure/SKILL.md) | Scaffolds a repository's folders and root files with a script, as a monorepo or a single project |

### Agents

| Agent | What it does |
| :--- | :--- |
| [`reviewer`](agents/reviewer.md) | Reviews the current changes, or the whole codebase, against the repository's own rules, and returns prioritised findings to choose from |

<details>
<summary><b>Repository layout</b></summary>
<br>

```text
stack/
├── skills/<name>/SKILL.md   # One folder per skill
├── agents/<name>.md         # One file per agent
├── templates/               # Starting points, never installed
├── docs/                    # How to use the commands, with a diagram of the flow
├── scripts/                 # The validator and the link script
├── .claude-plugin/          # Plugin files, read by Claude Code and Codex
├── .claude/skills, agents   # Links to skills/ and agents/, for Claude Code working in this repository
└── .agents/skills           # Link to skills/, for other agents working in this repository
```

</details>

## Use it from a clone

Choose this if you want to edit the skills, or want the agents in OpenCode or Cursor. It links the clone into your home folder, so every edit is live.

You need [Node.js](https://nodejs.org/) 24 or later and [pnpm](https://pnpm.io/). There is nothing else to install, except for `setup-file-structure`, which runs a script that needs [Python](https://www.python.org/) 3.8 or later.

```bash
git clone https://github.com/josefrancodev/stack.git
cd stack
pnpm run link
```

| What | Where it's linked | Who reads it |
| :--- | :--- | :--- |
| Skills | `~/.agents/skills` | Codex, Cursor, OpenCode |
| Agents | `~/.config/opencode/agents` | OpenCode |
| Agents | `~/.cursor/agents` | Cursor |

Run it again when a skill or agent is added, renamed or removed. For Claude Code, install the plugin as above, with the path to the clone in place of `josefrancodev/stack`.

### Preview and undo

```bash
pnpm run link --dry-run   # Show what would change
pnpm run link --undo      # Remove every link to this clone
```

The script never replaces or removes a file that it didn't create.

<details>
<summary><b>Cursor doesn't find the skills?</b></summary>
<br>

Some users report that Cursor doesn't read `~/.agents/skills`. Link the skill into its own folder instead:

```bash
mkdir -p ~/.cursor/skills
ln -s "$PWD/skills/<skill>" ~/.cursor/skills/<skill>
```

</details>

## Contributing

This is a personal stack, but fixes are welcome, and you're free to fork it and make it yours. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to add a skill or an agent.

## Licence

[MIT](LICENSE) © [José Franco](https://josefranco.dev)
