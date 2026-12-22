# Install jfstack

How to install, update and remove jfstack in [Codex](#codex), [OpenCode](#opencode), and [Cursor and other tools](#cursor-and-other-tools), and how to use it [from a clone](#from-a-clone). For Claude Code, see [the README](../README.md#claude-code).

> [!TIP]
> Pick one way to install for each tool, so that it doesn't find the same skill twice. The `skills` CLI sends anonymous usage data unless you set `DISABLE_TELEMETRY=1`.

## Codex

Run these in your terminal:

```bash
codex plugin marketplace add josefrancodev/skills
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

## OpenCode

Use the [`skills` CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add josefrancodev/skills --global --agent opencode
```

This installs the skills for all your projects. Leave out `--global` to install them only in the current one. For the agents too, [use a clone](#from-a-clone).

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

## Cursor and other tools

The same CLI supports [many more tools](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Change the name after `--agent`:

```bash
npx skills add josefrancodev/skills --global --agent cursor
```

## From a clone

Choose this if you want to edit the skills, or want the agents in OpenCode or Cursor. It links the clone into your home folder, so every edit is live.

You need [Node.js](https://nodejs.org/) 24 or later and [pnpm](https://pnpm.io/). There is nothing else to install, except for `setup-file-structure`, which runs a script that needs [Python](https://www.python.org/) 3.8 or later.

```bash
git clone https://github.com/josefrancodev/skills.git
cd skills
pnpm run link
```

| What | Where it's linked | Who reads it |
| :--- | :--- | :--- |
| Skills | `~/.agents/skills` | Codex, Cursor, OpenCode |
| Agents | `~/.config/opencode/agents` | OpenCode |
| Agents | `~/.cursor/agents` | Cursor |

Run it again when a skill or agent is added, renamed or removed. For Claude Code, install the plugin as in [the README](../README.md#claude-code), with the path to the clone in place of `josefrancodev/skills`.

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
