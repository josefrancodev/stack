# Worked example: a weekly client report

A consultant writes a report for a client every week from rough meeting notes. The work is sequential, each step deserves a look, and it repeats weekly. So it fits.

## Stages

| Stage | One job | The person reviews |
| :--- | :--- | :--- |
| `01-research` | Turn the raw notes into a clean list of facts, decisions and open questions | That nothing is wrong or missing |
| `02-draft` | Write the report from that list, following the template | Emphasis and wording |
| `03-final` | Produce the version to send, in the client's voice, with a subject line | The final text |

## Layout

```text
weekly-report/
├── AGENTS.md
├── CONTEXT.md
├── stages/
│   ├── 01-research/
│   │   ├── CONTEXT.md
│   │   ├── input/                  # The week's raw notes go here
│   │   ├── references/
│   │   │   └── fact-list-format.md
│   │   └── output/
│   ├── 02-draft/
│   │   ├── CONTEXT.md
│   │   ├── references/
│   │   │   ├── report-template.md
│   │   │   └── audit.md
│   │   └── output/
│   └── 03-final/
│       ├── CONTEXT.md
│       ├── references/
│       │   └── audit.md
│       └── output/
├── _config/
│   ├── client.md                   # Who they are, what they care about
│   └── voice.md                    # How to address them
└── setup/
    └── questionnaire.md
```

## One contract in full

`stages/01-research/CONTEXT.md`:

```markdown
# 01 Research

Turn the week's raw notes into a clean list of facts, decisions and open questions.

## Inputs

| Source | File | Section | Why |
| :--- | :--- | :--- | :--- |
| Raw notes | `input/` | All files | The material for this week |
| Format | `references/fact-list-format.md` | Full file | The shape of the output |
| Client | `../../_config/client.md` | "Priorities" only | To mark what matters to them |

## Process

1. Read every file in `input/`.
2. List each fact, decision and open question once, with the note it came from.
3. Mark the items that touch one of the client's priorities.
4. Put anything unclear under "To confirm". Don't guess.

## Outputs

| Artefact | Location | Format |
| :--- | :--- | :--- |
| Fact list | `output/<client>-<week>-facts.md` | As in `references/fact-list-format.md` |
```

## A run

1. **Setup, once.** The person says "setup". The agent asks the questionnaire in one go: the client's name, their priorities, how formal to be. It fills in `_config/` and confirms that no placeholder is left.
2. **Stage 1.** The person drops the week's notes into `stages/01-research/input/` and asks for the research stage. The agent reads the contract, loads the three inputs, writes the fact list, and stops.
3. **Review.** The person opens the fact list, corrects a date and deletes an item that was confidential.
4. **Stage 2.** The agent reads the edited fact list. The deleted item is gone, so it never reaches the draft. The agent fills the template, runs the audit and writes the draft. Then it stops.
5. **Review.** The person reorders two sections.
6. **Stage 3.** The agent reads the edited draft and the voice guide, writes the final version and a subject line, and runs the audit that checks the final text against the draft.
7. **Status.** At any point, "status" answers: `01-research` complete, `02-draft` complete, `03-final` pending.

## Next week

The person clears the three `output/` folders and the `input/` folder, or copies the workspace, and drops in the new notes. Nothing else changes. If they found themselves reordering the same sections again, they change `report-template.md` once, and every later run follows it.
