---
name: architecture-icm
description: "Structures simple AI workflows with the Interpretable Context Methodology (ICM): a folder of numbered stages, each with a plain-text contract and an output a person reviews. Use when setting up, running or reviewing a sequential, linear, repeatable AI workflow or pipeline."
---

# Interpretable Context Methodology

Build an AI workflow as a folder, not as code. Numbered folders are the stages, plain Markdown files carry the instructions, and one agent reads only what the current stage names. A person reviews each stage's output before the next one runs.

This follows the [ICM paper](https://arxiv.org/abs/2603.16021) and its [repository](https://github.com/RinDig/Interpretable-Context-Methodology), where it is also called the Model Workspace Protocol. Treat it as a practical convention: its evidence so far is an informal survey of its users.

## When it fits

Use it when all three are true:

1. **Sequential:** step 2 follows step 1, in a fixed order.
2. **Reviewable:** a person should check, and may edit, the result of each step.
3. **Repeatable:** the same workflow will run again on new material.

Typical cases are content production, research, reports, training material and document analysis.

Don't use it for agents that collaborate in real time, for many runs at once, or for logic that branches automatically. Handing over through files is too slow for the first two, and scripting the branches turns the folder into the framework it was meant to avoid. Say so, and recommend an orchestration framework or plain code instead. A workflow with one step needs no workspace either: a single prompt will do.

## The five principles

- **One stage, one job.** A stage that does two things can't be reviewed or rerun cleanly. Split it.
- **Plain text as the interface.** Instructions, references and outputs are files a person can open and edit. No database, no hidden state.
- **Layered context loading.** The agent loads only what the current stage lists. More context doesn't improve the output. It makes it worse.
- **Every output is an edit surface.** The person edits a stage's output in place, and the next stage reads whatever is there.
- **Configure the factory, not the product.** Stable material, such as voice, templates and rules, is set up once. Each run only supplies new input.

## The workspace

```text
weekly-report/
├── AGENTS.md              # Layer 0: what this is, the folder map, naming
├── CONTEXT.md             # Layer 1: which stage handles which request
├── stages/
│   ├── 01-research/
│   │   ├── CONTEXT.md     # Layer 2: the stage contract
│   │   ├── references/    # Layer 3: stable material for this stage
│   │   └── output/        # Layer 4: what this run produced
│   ├── 02-draft/
│   └── 03-final/
├── _config/               # Layer 3: voice, brand, templates
├── shared/                # Layer 3: material several stages use
└── setup/
    └── questionnaire.md   # Asked once, when the workspace is created
```

The number sets the order, and stage N+1 reads the `output/` of stage N. Names are lowercase with hyphens, and stage numbers have two digits.

The paper keeps the root map in a file that one agent loads automatically. Use `AGENTS.md`, which most agents read. If one needs its own file name, add that file with a single line that points to `AGENTS.md`.

| Layer | File | Answers | Size guide |
| :--- | :--- | :--- | :--- |
| 0 | `AGENTS.md` | Where am I? | About 800 tokens, always loaded |
| 1 | Root `CONTEXT.md` | Where do I go? | About 300 tokens |
| 2 | Stage `CONTEXT.md` | What do I do? | 200 to 500 tokens, under 80 lines |
| 3 | `references/`, `_config/`, `shared/` | What rules apply? | Each file under 200 lines |
| 4 | `output/` | What am I working with? | Changes every run |

A stage should load about 2,000 to 8,000 tokens in total. If it needs much more, it is doing more than one job.

## The stage contract

Every stage's `CONTEXT.md` has the same three parts, and nothing else of substance:

```markdown
# 02 Draft

Turn the research notes into a first draft of the report.

## Inputs

| Source | File | Section | Why |
| :--- | :--- | :--- | :--- |
| Previous stage | `../01-research/output/` | Full file | The facts to report |
| Voice | `../../_config/voice.md` | "Tone" only | How the client is addressed |
| Template | `references/report-template.md` | Full file | The section order |

## Process

1. Read the research notes as they are now, including the person's edits.
2. Fill each section of the template from the notes. Add no fact that isn't in them.
3. Check the draft against the audit list in `references/audit.md`, and revise until it passes.

## Outputs

| Artefact | Location | Format |
| :--- | :--- | :--- |
| Draft report | `output/<topic>-draft.md` | Markdown, following the template |
```

- **It points, and never contains.** The contract names reference files. The material itself lives in those files, so that it can change without touching the contract.
- **Inputs name sections,** not whole files, wherever a section is enough.
- **The process is numbered steps** in plain language that the person running it can follow and change.

## Building a workspace

- [ ] 1. Check that the work fits, with the three questions above. If it doesn't, say so and stop.
- [ ] 2. List the stages. Give each one job, and name it for what it produces. Three to five is typical.
- [ ] 3. Separate what is stable from what changes. Stable material goes in `_config/`, `shared/` or a stage's `references/`. Each run's material goes in `output/`.
- [ ] 4. Write the root `AGENTS.md` and `CONTEXT.md`, then each stage contract.
- [ ] 5. Write `setup/questionnaire.md` for what only the person knows, such as audience and voice. Ask it all at once, with defaults, and never again.
- [ ] 6. Check it: every stage has the three parts, every input path exists, no contract passes 80 lines, and nothing points backwards.
- [ ] 7. Hand it over with how to run it. Don't run a stage unless asked.

## Running a stage

- [ ] 1. Read `AGENTS.md`, the root `CONTEXT.md`, then the contract of the stage to run.
- [ ] 2. Load only the inputs that contract lists. Take the previous stage's output as it is now. Never regenerate it, and never undo the person's edits.
- [ ] 3. Follow the process, and run any audit it names before writing.
- [ ] 4. Write the result to that stage's `output/`, in the named format.
- [ ] 5. Stop. Tell the person what was written and what to review. Start the next stage only when they say so.

When asked for the status, list each stage as complete or pending by whether its `output/` holds a result.

## Gotchas

- **Don't read around the contract.** Browsing the whole workspace "for context" defeats the method. If something is missing, the contract is wrong: fix it there.
- **Don't learn from old outputs.** Style and rules come from reference files. Copying a previous run repeats its mistakes.
- **Don't run the whole pipeline in one go.** The review between stages is the point. Chain stages only if the person asks for it.
- **A person may branch, the workspace may not.** They can skip a stage or rerun one. Don't add conditions or loops to the contracts.
- **Keep each rule in one place.** When two files state the same rule, they drift apart. One holds it, and the others point to it.
- **Outputs are per run.** Don't commit them with the workspace, unless the person wants a record. Keep empty folders with a placeholder file.

## More detail

- Read [references/workspace.md](references/workspace.md) when creating a workspace: every file, with templates to copy.
- Read [references/patterns.md](references/patterns.md) when a stage needs a checkpoint, an audit or shared material, or when reviewing a workspace.
- Read [references/example.md](references/example.md) for one workspace from start to finish.
