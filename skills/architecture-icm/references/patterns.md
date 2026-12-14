# Patterns for stage contracts

These come from the conventions of the ICM repository. Use them when writing or reviewing a workspace.

## One-way references

A stage points to earlier outputs and to stable material. Nothing points back: not to a later stage, and not from a reference file to a stage. This keeps the order readable from the folder names alone, and lets a stage be rerun without touching the ones before it.

## One home per rule

Each rule lives in one file. Other files point to it and never restate it. When the voice changes, one file changes.

## Route to sections

An Inputs row names the part that is needed: "Tone only", "Sections 2 and 3". Write "Full file" only when the whole file is truly needed. Loading a full style guide to use two lines of it wastes the stage's attention.

## Contracts point, references hold

A contract may describe a reference file in one sentence. It never includes the material. If a contract quotes a template or a rule, move that text to a reference file.

## Specifications are contracts

When a stage writes a specification for a later stage, it says what must be true, not how to build it. A brief for a slide says its message and its content, and leaves fonts and positions to the stage that makes the slide.

## Checkpoints

Add one where a stage has a real choice that belongs to the person, such as picking an angle from several. Put a small table in the Process:

| After step | The agent presents | The person decides |
| :--- | :--- | :--- |
| 2 | Three possible angles, one line each | Which angle to write |

The agent stops there and waits. Use checkpoints sparingly: a stage with several is probably two stages.

## Audits

A checklist that the agent runs before it writes the output. If any item fails, it revises and runs the list again. Keep the list in the stage's `references/`, and name it in the Process.

```markdown
# Audit: draft

- [ ] Every figure appears in the research notes.
- [ ] Every section of the template is present, in order.
- [ ] No sentence promises something that the notes don't support.
```

An audit is most useful where one stage must stay faithful to another, such as a final version that must not drift from the approved draft.

## Guides, not examples

An agent learns how to write from guides in the reference files, not from earlier outputs. An output shows one result, with its flaws and its edits. A guide states the rule. When the person keeps making the same edit, move that correction into the guide.

## Tool setup guides

If a stage needs a tool installed, put the setup steps in that stage's `references/`, written for someone who has never used the tool. The contract points to it.

## Scripts for what isn't language work

Sorting files, converting formats or calling an API is a job for a small script, not for the model. Keep the script in the stage folder, and have the Process say when to run it. The stage is still one job with one output.

## Signs that a workspace needs work

- A contract over 80 lines, or a stage loading far more than 8,000 tokens: split the stage, or route to sections.
- The person rewrites the same thing in every run: the fix belongs in a reference file.
- A stage's output is never edited and never read by a person: merge it into the next stage.
- The middle stages need heavy edits: the first stage is passing on too little, or the contract is vague.
- Steps that say "if … then go to stage …": the work isn't linear, and ICM may be the wrong choice.
