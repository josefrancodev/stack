<div align="center">

# jfstack

**The skills and agents I give to my coding agents.**<br>
Written once, in portable formats. Plug them into the tool you already use.

[![CI](https://github.com/josefrancodev/skills/actions/workflows/ci.yml/badge.svg)](https://github.com/josefrancodev/skills/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)


[Install](#install) · [How to use](#how-to-use) · [What's inside](#whats-inside) · [Contributing](#contributing)

</div>

---

## Install

| Tool | How | Skills | Agents | Updates |
| :--- | :--- | :---: | :---: | :--- |
| [**Claude Code**](#claude-code) | Plugin | ✅ | ✅ | Automatic, once you turn them on |
| [**Codex**](docs/install.md#codex) | Plugin | ✅ | – | Automatic, when Codex starts |
| [**OpenCode**](docs/install.md#opencode) | `skills` CLI | ✅ | [From a clone](docs/install.md#from-a-clone) | One command |
| [**Cursor and others**](docs/install.md#cursor-and-other-tools) | `skills` CLI | ✅ | [Cursor, from a clone](docs/install.md#from-a-clone) | One command |

### Claude Code

Run these inside Claude Code:

```text
/plugin marketplace add josefrancodev/skills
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

### Other tools

[docs/install.md](docs/install.md) has the commands for Codex, OpenCode, Cursor and the other tools. It also explains how to use jfstack [from a clone](docs/install.md#from-a-clone), if you want to edit the skills.

## How to use

Most skills load on their own, when the agent sees work that matches them. To hand over a piece of work or a question, start with the `do` and `ask` commands:

```text
/jfstack:do add a date filter to the orders list
/jfstack:ask why do we debounce the search box twice?
```

[How to use](docs/how-to-use.md) explains every command, with a diagram of its flow.

## What's inside

| Folder | What it holds | Format |
| :--- | :--- | :--- |
| [`skills/`](skills/) | How to do a task, loaded only when it's needed | [Agent Skills](https://agentskills.io/specification) |
| [`agents/`](agents/) | Roles that work in their own context, such as a reviewer | Markdown, with only the fields that tools share |
| [`templates/`](templates/) | Starting points for a new skill or agent | Markdown |

[What's inside](docs/whats-inside.md) lists every skill and agent with what it does, and the repository layout.

## Contributing

This is a personal stack, but fixes are welcome, and you're free to fork it and make it yours. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to add a skill or an agent.

## Licence

[MIT](LICENSE) © [José Franco](https://josefranco.dev)
