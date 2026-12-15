---
name: polish-open-source
description: Audits an existing repository before it goes public and proposes fixes, such as a restructured README, a licence the user chooses, missing community files and the removal of sloppy or misleading documentation. Use when preparing, polishing or reviewing a repository for open source or a public release.
---

# Polish for open source

Make an existing repository presentable to people who have never seen it: audit it, propose each fix, and apply only what the user accepts.

A public repository is judged in the first minute, by its README, its licence and whether its documentation can be trusted. So the work here is to report honestly what a visitor would find, and to fix it without inventing anything.

## Workflow

- [ ] 1. **Read the repository.** The README, the documents, the manifests, the CI files and the host's folder, such as `.github/`. Note the host, the default branch, and whether the project is a library, a tool or an application. Run nothing.
- [ ] 2. **Audit it** in the four parts under "The audit".
- [ ] 3. **Present the findings** in the format under "What to present", worst first, each with its proposed fix. Then stop.
- [ ] 4. **Ask what the fixes need:** always the licence, and whatever else only the user knows, such as a contact for reports. Put all the questions in one message, with the findings.
- [ ] 5. **Apply what the user accepted, and only that.** Show the new README in full before replacing the old one.
- [ ] 6. **Check the result:** every link and path resolves, every command in the documents exists, no placeholder is left, and every fact from the old README is present or was approved for removal.
- [ ] 7. **Report** what changed, what the user refused, and what is left for them to do on the host.

## The audit

**1. Community files.** For each file in [references/community-files.md](references/community-files.md), report it as missing, present, or present but thin, and say what is wrong. Suggest only the files that fit the size of the project.

**2. The README.** Compare it with the pattern in [references/readme.md](references/readme.md): does it say what the project is in its first lines, can a visitor install and try it by copying commands, and is the secondary detail out of the way?

**3. Slop and poor documentation.** Read the documents, the comments and the user-facing text for what makes a project look careless:

- **Machine-written filler:** hype words, empty summaries, chat leftovers such as "Certainly, here is", decorative emojis and placeholder text. If the guidelines-writing skill is available, use it to find and fix these.
- **Documentation that misleads:** commands that don't exist, broken links, steps that no longer match the code, and sections that are empty or say "TODO".
- **Documentation that is missing:** no install or usage steps, options that aren't documented, no example.
- **Leftovers:** commented-out blocks, stale generated files, debug notes and unfinished drafts.

Give each finding its file and line. Fix prose, comments and documents. Report a problem in the code itself, and leave the code alone: refactoring is another task.

**4. Before going public.** Check for secrets, private details and files that shouldn't be published, as described in [references/community-files.md](references/community-files.md). Report them first, above everything else.

## The licence

Always ask the user which licence they want. Ask even when the repository already names one, and even when the request says "add a licence" as if the choice were obvious. Never choose for them, and never write or edit a licence text from memory.

[references/licences.md](references/licences.md) has the question to ask, a neutral comparison for a user who wants help, where the official texts are, and which lines to fill in. Read it before writing `LICENSE`.

## What to present

```text
Audit of <repository>

Before going public
1. config/dev.env, line 3: an API key is committed. Revoke it, remove the file and add it to .gitignore.

Community files
2. LICENSE: missing. Which licence do you want? package.json says "ISC", which is the default of npm init.
3. CONTRIBUTING.md: missing. I can write one from the scripts in package.json.
4. SECURITY.md: missing. I need a private contact for reports.
   Skipped: CODEOWNERS and SUPPORT.md, since there is one maintainer.

README
5. It opens with the build history, and says what the tool does only in the fourth paragraph.
6. The install command uses a package name that isn't in package.json.
   Proposed: the restructured README below. Nothing is removed except the items listed under it.

Slop and documentation
7. README.md, lines 40 to 52: a "Why choose us" section with no facts. Remove.
8. docs/usage.md, line 12: describes a --watch flag that the code doesn't have.
9. src/cli.ts, lines 88 to 120: a commented-out block. Remove.

On the host, for you
- Add a description and topics, and turn on private vulnerability reporting.

Which of these should I apply? I need answers for 2 and 4 first.
```

## Rules

- **Propose, then apply.** Nothing is written before the user answers. A general "polish it" is a request for the audit, not a yes to each fix.
- **Never delete or replace without showing it.** For a removal, name the file and the lines. For a rewrite, show the result. Don't remove a file the user didn't agree to remove.
- **Invent nothing.** No features, badges, contacts, response times, version numbers or claims that the repository or the user didn't give you. Ask, or leave it out.
- **Keep every fact** when restructuring. A better layout that loses an install step is worse than the original.
- **Templates are starting points.** [assets/](assets/) holds one for each community file and for the README. Fill every placeholder from evidence, and cut what doesn't apply.

## Gotchas

- **A secret in the history stays there.** Removing the file doesn't make the key safe. Say that it must be revoked, and leave history rewriting to the user.
- **The manifest's licence may be a default.** Tools write one when a project is created. That is why the question is always asked.
- **A badge is a claim.** Add one only when the thing it reports exists and passes.
- **Fancy isn't the goal.** The centred header, tables and collapsed blocks are there so a visitor finds things faster. Don't add decoration that carries nothing.
- **Agent instruction files are separate.** Don't create `AGENTS.md` here. If the user wants one, the setup-agents-md skill covers it.
- **Don't commit or push** unless asked. If asked, the guidelines-git skill covers the commits when it is available.
- **Not every project needs every file.** A long list of files on a small project is its own kind of noise.

## Example

Input:

```text
i want to open source this next week, can you get it ready?
```

Output: the audit in the format above, with the licence question and any other question in the same message. Nothing is written until the user answers.
