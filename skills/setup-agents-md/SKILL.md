---
name: setup-agents-md
description: Proposes a short AGENTS.md for a repository from a bundled template and from evidence in the repository's own files, and writes it after the user agrees. Use when creating, reviewing, trimming or updating AGENTS.md, CLAUDE.md or other instruction files for coding agents.
---

# Set up AGENTS.md

Propose an `AGENTS.md` that tells a coding agent what it couldn't work out from the repository itself, in as few lines as that takes. Write it only after the user agrees.

The file is loaded into every session, so each line costs something on every task. Studies of these files found that long ones, and ones a model generated from the code, make agents slower and no better. That is why this skill proposes line by line, with evidence, and lets the user decide.

## Workflow

- [ ] 1. **Find the existing instruction files:** `AGENTS.md` and `CLAUDE.md` at the root and in subfolders, and files for other tools, such as `.claude/rules/`, `.cursor/rules/`, `.cursorrules`, `.github/copilot-instructions.md` and `GEMINI.md`. If there is one, this is a review: see "An existing file".
- [ ] 2. **Collect evidence from the repository.** Read, and run nothing:
  - Manifests, task runners and scripts, for the exact commands.
  - CI files, for what must pass before a merge.
  - Formatter, linter and type checker configuration, for what tools already enforce.
  - The README, the contributing guide and decision records, for what is already written down.
  - Workspace files, to see whether this is a monorepo.
- [ ] 3. **Ask the user for what the files can't show,** in one message: mistakes that agents keep making here, parts that must not be touched or that need approval first, and steps that aren't written anywhere. Skip a question that the repository already answers.
- [ ] 4. **Draft from [assets/AGENTS.md.tmpl](assets/AGENTS.md.tmpl),** following "Fill the template" below.
- [ ] 5. **Present the proposal** in the format under "What to present", then stop and wait.
- [ ] 6. **Write the file after a yes,** with the changes the user asked for.
- [ ] 7. **Check it:**
  - It has fewer than 100 lines, or the user accepted more. Past 200, move a topic out.
  - Every command exists in the repository as written.
  - Every link and path resolves.
  - No `<placeholder>` is left, and no section is empty.
- [ ] 8. **Report** what was written and what the user should still decide.

## Fill the template

The template has two kinds of content.

**Slots,** in angle brackets: the title, the one-sentence summary, `Commands`, `Structure` and `Gotchas`. Fill them from the evidence and the user's answers. Remove a section that has nothing to say.

- **Commands:** the exact commands for install, build, test, lint and type check, with flags, and how to run a single test. Copy them from the manifest or the CI file. Never write one that you didn't find.
- **Structure:** only folders whose purpose isn't clear from the name, or the areas of a monorepo. Not a tour of the tree: the agent can list files itself.
- **Gotchas:** where the code misleads, what must not be edited, and what the user had to correct before. Give the reason for each.

**Default lines,** under `Principles`, `Code`, `Writing` and `Workflow`: the author's defaults for any project. For each line:

- Keep it if it applies to this repository and nothing enforces it already.
- Drop it if it can't apply, such as accessible user interfaces in a repository with no interface, or static typing in a language without it.
- Drop it if a tool enforces it. A formatter does the job every time, and at no cost in context.
- Replace it when the repository does something else. The project wins: if its history uses another commit convention, write that one.
- Make it concrete when the evidence allows: "run the project's formatter, linter and relevant tests" becomes the three commands.

Then test every line of the draft:

1. Would an agent get this wrong without the line?
2. Does it apply to most tasks here?
3. Can it be checked?
4. Does it come from a file or from the user?

A line that fails one of these goes in the "Left out" list, not in the file. [references/practices.md](references/practices.md) has the reasons and their sources. Read it when a choice is unclear, when the user questions a cut, or when trimming a long file.

## What to present

Show the whole draft, then where each part comes from, then what was left out. The user must be able to accept or refuse each line.

```text
Proposed AGENTS.md (34 lines)

<the full draft>

Where it comes from
- Commands: package.json scripts, .github/workflows/ci.yml
- "Don't edit src/generated/": your answer
- Principles, Code, Workflow: template defaults, 9 of 14 kept

Left out
- "Make user interfaces accessible": the repository has no interface
- "Use sentence case for headings": markdownlint enforces it (.markdownlint.json)
- Folder overview: the README already has one, and the names are clear

For you to decide
- Force pushes to main: you called this a hard rule. A prose file can't enforce it, so a branch protection rule would.

Write this file?
```

## An existing file

- Don't replace it. Propose changes as a list: what to cut, what to add, what to reword, each with its reason. Show the resulting file and its line count before and after.
- Keep the user's own wording where a line passes the four tests.
- Offer the template's default lines that are missing and that apply. Don't add them unasked.
- If rules live in several tools' files, propose keeping the text in `AGENTS.md` and making each other file point to it. For Claude Code, that is a `CLAUDE.md` whose only content is `@AGENTS.md`. Don't delete or empty another tool's file without a yes for that file.

## Monorepos

Keep the root file to what holds everywhere. When one project needs its own commands or rules, propose a small `AGENTS.md` inside that project's folder. It adds to the root file and must not contradict it, because tools read both.

## Gotchas

- **Don't write from the file tree.** A draft made by describing the code is the kind that studies found unhelpful. Every line needs a source that isn't your own summary of the code.
- **Don't invent commands or conventions.** If the repository has no test command, say so in "For you to decide". Don't guess one.
- **A rule with no exceptions needs enforcing.** An instruction file is advice that an agent usually follows. Point the user to a CI check, a Git hook or a tool permission for such a rule, and keep at most a one-line reminder in the file.
- **No capitals for emphasis.** They make a rule over-applied. Give the reason for the rule.
- **Personal preferences stay out.** What only one developer wants belongs in their own, uncommitted instructions.
- **Short isn't the goal by itself.** A repository with real traps needs its gotchas. Cut what the agent can find, not what it can't.
- **Nothing that will date, and no secrets.**

## Example

Input:

```text
set up an AGENTS.md for this repo
```

Output: after reading the repository, one message with the questions that its files can't answer. Then the proposal in the format above, and nothing written until the user says yes.
