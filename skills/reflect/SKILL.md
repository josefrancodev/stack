---
name: reflect
description: Reflects on the current session and writes what it taught into the repository's existing skills, agents and instruction files, so the next session starts with it. Use only when the user asks for it by name. Never use it on your own.
disable-model-invocation: true
---

# Reflect

Turn what this session taught into changes to the repository's skills, agents and instruction files, so that the next session doesn't have to learn it again.

A session ends and its context is lost. The files that an agent loads are the only part that carries over, so a finding counts as stored when it sits in the file that the next agent will read at the moment it needs it.

## Workflow

Copy this checklist and tick off each step:

- [ ] 1. **Collect the findings.** Go back through the session and list what a new agent would have needed to know at the start. See [What counts as a finding](#what-counts-as-a-finding). If the user gave text with the command, treat it as the focus: reflect on that first, and count what it states as a finding of its own.
- [ ] 2. **Read what the repository already has.** Find its instruction files, its skills and its agents, and read the ones a finding could belong to. Also find how the repository says to change them: its instruction files and its contributing guide. Drop each finding that is already written down.
- [ ] 3. **Place each finding** in the file that loads when the finding matters. See [Where a finding goes](#where-a-finding-goes).
- [ ] 4. **Ask before you create.** If a finding has no existing skill, agent or instruction file to go in, don't create one. Hold it back as a question for the report: what the finding is, what you would create and why no existing file fits. Finish steps 5 and 6 for the other findings first, so that one open question doesn't keep the rest from being stored. When the user says yes, create the file with steps 5 and 6.
- [ ] 5. **Make the changes.** Follow the repository's own rules for changing these files. To change or create a skill, use the skill-creator skill if it is installed. See [How to write a finding](#how-to-write-a-finding).
- [ ] 6. **Validate.** Run the checks the repository has for these files, fix what they report and run them again. If there are none, read each changed file from the top, as an agent that never saw this session.
- [ ] 7. **Report** in the form shown in the example. Don't commit, unless the user asked.

If the session has no finding worth keeping, say so in a sentence or two, change nothing and stop there. A short, uneventful session is a normal result.

## What counts as a finding

Look for the moments where the session lost time or changed direction:

- The user corrected you, or steered you away from an approach.
- You guessed something about the repository and the guess was wrong.
- A command, a check or a step failed until you learnt how it works here.
- A skill or an instruction was unclear, missing, out of date or wrong, or it didn't load when it should have.
- The user stated a preference or made a decision that will apply again.

Keep a finding only if all three hold:

- **It would change what an agent does.** "The tests need the database running first" changes it. "The session went well" doesn't.
- **It will apply again,** to other tasks and other sessions. The state of this task, its plan and its result don't.
- **The repository doesn't already record it** where an agent doing that work would read it. What the code, the history or a loaded file shows is already stored. A rule that sits only in a document that agents don't load is stored for people: point to it from a file that loads, or move it, so that there is still one copy.

An instruction that was written down and still not followed is a finding about that instruction. Look for why it failed: it sits in a file that didn't load, it is worded so that it didn't match the case, or another line contradicts it. Fix that cause. If the session doesn't show the cause, report the finding and leave the file alone, because a guess adds words without fixing anything.

## Where a finding goes

Choose the narrowest file that loads when the finding is needed. Each line in an always-loaded file is read in every session, whether the task needs it or not.

| The finding is about | It goes in |
| :--- | :--- |
| This repository, whatever the task: a command, a constraint, a convention | The instruction file, such as `AGENTS.md` |
| How to do one kind of task | The skill for that task |
| When a skill should load, or which skill to load | That skill's description, or the index that lists it |
| How one agent does its work, or what it returns | That agent's file |

If a script or a check could enforce a finding, still write it where the table says, and suggest the check in the report. A check holds every time and a rule in prose doesn't, but new code is the user's decision.

Change only files that the repository owns. A skill that was installed from elsewhere, such as a plugin, is a copy: an edit to it is lost at the next update. Report that finding as a suggestion for the skill's source.

## How to write a finding

- **Write the rule, not the story.** The next agent needs "Run the migrations before the tests, because the tests read the schema", and has no use for what happened in this session.
- **Give the reason** in a clause. An agent that knows why can handle the case the rule didn't foresee.
- **Edit before you add.** If a line was wrong or unclear, fix that line. If a new line makes an old one false, remove the old one. A file that only grows ends up with rules that disagree.
- **Match the file:** its voice, its format and its length. A file that is kept short on purpose gets one line, or a line swapped for a better one.
- **Keep it general.** A finding that only fits the one case from this session will not match the next one.
- **Keep it public.** Leave out secrets, personal data and anything the user said in confidence.

## Gotchas

- Don't store a finding in the tool's own memory or in a new notes file. Other tools and other people don't read those, and the user asked for the repository to improve.
- Don't record what was done. A list of this session's changes belongs in the commit message.
- Don't turn one bad moment into a rule in capital letters. Louder words don't fix an instruction that sits in the wrong file.
- Don't rewrite a file to hold one finding. A small edit can be reviewed and reverted.

## Example

Input:

```text
reflect
```

Output:

```text
Five findings, two stored.

Stored
- `AGENTS.md`: added "Run `pnpm db:up` before `pnpm test`, because the tests need the database", under Commands. The tests failed twice before I found this.
- `skills/release-notes/SKILL.md`: step 3 now says to read the merged pull requests and not the commit subjects, because a squashed commit hides what changed. You corrected this once in the session.

Needs your answer
- No skill covers database migrations, and I wrote two by trial and error. Shall I create `guidelines-migrations` with the order that worked: generate, review the SQL, apply?

Suggested
- A check could enforce the `pnpm db:up` rule: `pnpm test` could fail early with a message when the database is down.

Dropped
- You asked for British spelling: `AGENTS.md` already says it, under Style.

Checked with `pnpm run validate`: passed.
```

Leave out a group that has nothing in it. "Suggested" holds what you didn't change: a check that could enforce a finding, a finding for the source of an installed skill, and an instruction that wasn't followed for a reason the session doesn't show.
