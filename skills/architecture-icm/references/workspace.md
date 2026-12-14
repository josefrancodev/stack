# The workspace in detail

## Naming

- Folders and files: lowercase, with hyphens, and no spaces.
- Stage folders: a two-digit number, a hyphen and what the stage produces, such as `01-research`. The paper writes an underscore, and its repository writes a hyphen. Use the hyphen.
- Outputs: `<topic>-<artefact>.md`, such as `acme-week-12-draft.md`.
- Placeholders that the setup fills in: `{{SCREAMING_SNAKE_CASE}}`.
- An empty folder that must exist holds a placeholder file, such as `.gitkeep`.

## `AGENTS.md` (layer 0)

Loaded in every session, so keep it short. It holds:

- one or two sentences on what the workspace produces, and for whom
- the folder map
- the naming rules
- the two commands a person can give: "setup" and "status"
- the rule that a stage's contract decides what gets loaded

```markdown
# Weekly client report

Turns the week's meeting notes into a report for {{CLIENT_NAME}}.

## Map

- `CONTEXT.md`: which stage handles which request
- `stages/`: the three stages, in order
- `_config/`: voice and report template
- `setup/questionnaire.md`: run once, on "setup"

## Rules

- Do one stage at a time, and stop after it for review.
- Load only what the stage's `CONTEXT.md` lists.
- On "status", list each stage as complete or pending.
```

## Root `CONTEXT.md` (layer 1)

A routing table and nothing more: what the person may ask, and which stage answers.

```markdown
# Routing

| When asked to | Go to |
| :--- | :--- |
| Collect or summarise the week's notes | `stages/01-research/` |
| Write or revise the draft | `stages/02-draft/` |
| Produce the version to send | `stages/03-final/` |
| Set up or change the voice, client or template | `setup/questionnaire.md` |
```

## Stage `CONTEXT.md` (layer 2)

The control point of the whole workspace. Its shape is fixed: a one-line purpose, then Inputs, Process and Outputs. The template is in the skill's main file.

Keep it between 25 and 80 lines. If it grows past that, either reference material has leaked into it, or the stage has two jobs.

Two optional parts go inside Process when a stage needs them:

- a checkpoint table, where the agent stops inside a stage for a decision
- an audit, which is a checklist run before writing the output

Both are described in [patterns.md](patterns.md).

## Reference material (layer 3)

Stable from run to run. This is "the factory".

- `stages/<stage>/references/`: used by that stage only, such as its template, its audit list or a guide to a tool it needs.
- `_config/`: what makes the output yours, such as voice, brand or design rules. The setup fills these in.
- `shared/`: anything two or more stages use.
- `skills/`: optional bundled know-how about the domain.

Keep each file under 200 lines, with one topic per file. Split a longer one, so that a stage can load only the part it needs.

## Working artefacts (layer 4)

`stages/<stage>/output/` holds what a run produced. This is "the product".

- A stage writes only to its own `output/`.
- The next stage reads it as it is, after the person's edits.
- Source material for the first stage, such as raw notes, goes wherever the first contract says. A folder such as `stages/01-research/input/` is a simple choice.
- For a new run, clear the outputs or copy the workspace. Don't mix two runs in one set of folders.

## `setup/questionnaire.md`

Run once, when the person says "setup". It collects what only they know, and writes the answers into the `{{PLACEHOLDERS}}` in `_config/` and `AGENTS.md`.

- Ask everything in one pass, as a flat list.
- Ask only about the workspace as a whole, never about one run.
- Offer a default for every question.
- Don't ask what can be worked out from an earlier answer.
- Afterwards, check that no placeholder is left anywhere.

## Checking a workspace

- [ ] Every stage folder has `CONTEXT.md`, `references/` and `output/`.
- [ ] Every stage contract has Inputs, Process and Outputs, and stays under 80 lines.
- [ ] Every path in an Inputs table exists.
- [ ] Each stage after the first reads the output of the one before it.
- [ ] No stage reads the output of a later stage.
- [ ] No reference file passes 200 lines.
- [ ] No placeholder is left after setup.
- [ ] Stage numbers have no gaps and no repeats.
