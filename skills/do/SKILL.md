---
name: do
description: Carries out a piece of work from start to finish as one flow, which reads the rules, plans, routes each part to the right way of working, verifies and reports. Use only when the user asks for it by name. Never use it on your own.
disable-model-invocation: true
---

# Do

Take the user's request from prompt to verified result, one stage at a time.

Each stage has its own file in `references/`. Read a stage's file when you reach that stage, and not before: the files are short, and reading only the one you need keeps your attention on the work in front of you.

## Flow

Copy this checklist and tick off each step:

- [ ] 1. **Read the rules.** Load the skills named `rules`, `guidelines` and `principles`, in that order, and whatever each one tells you to load for this work. Load each one by name with your harness's own way of loading a skill, and don't open its file yourself: the harness finds the installed copy wherever it lives, and a path you guess may not exist or may be another copy. Read a skill's `SKILL.md` directly only if the harness has no way to load a skill. If one isn't installed, carry on without it. The repository's own instructions come first, then rules, then guidelines, then principles.
- [ ] 2. **Plan.** Read [references/plan.md](references/plan.md). It ends with a goal, a way to check it and a list of parts.
- [ ] 3. **Route.** Read [references/route.md](references/route.md) and pick the route for the next part. Then read only that route's file and do the part.
- [ ] 4. **Verify.** Read [references/verify.md](references/verify.md). A question that was only explained needs no verification, so go straight to step 6.
- [ ] 5. **Check the goal.** See below. If it isn't reached, go back to step 3.
- [ ] 6. **Prepare the output.** Read [references/output.md](references/output.md).

## Routes

| The part is | Route |
| :--- | :--- |
| A question to answer | [references/explain.md](references/explain.md) |
| Behaviour that differs from what was intended | [references/fix-defect.md](references/fix-defect.md) |
| Behaviour that doesn't exist yet | [references/implement-feature.md](references/implement-feature.md) |
| The same behaviour in a different structure | [references/refactor.md](references/refactor.md) |

## Check the goal

The goal is reached when all three are true:

- every part in the plan is done;
- the last verification passed, with nothing skipped;
- the check that the plan named for the goal holds.

If one is false, go back to step 3 with what is left. A failed verification is a new part: route it like any other, usually as a defect.

Count the rounds. After three rounds in which the same thing still fails, stop work on that part and log what you tried, what you saw and what you think is in the way. Carry on with the parts that don't depend on it, and report it in the output. Another attempt at the same idea rarely works, and it buries the user in changes they then have to undo.

## Gotchas

- Don't skip step 1 because the task looks small. Small tasks are where a rule gets broken without anyone noticing.
- Don't count a skill as loaded because you read its file. In step 1, loading means the harness loaded it by name.
- Don't mix routes in one part. A fix with a refactor folded into it can't be reviewed or reverted on its own.
- Don't stop to ask. The user reads the result later, so decide, note the decision and carry on. The one exception is an irreversible action, such as a force-push, deleting live data or sending a message: ask before it, every time.
- Don't commit, push or open a pull request unless the user asked for it. This flow ends with a report.
