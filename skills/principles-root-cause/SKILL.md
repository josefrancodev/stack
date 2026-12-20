---
name: principles-root-cause
description: States the principle that a problem is fixed at its root cause, found by reproducing it and asking why, and not at its symptom. Use when fixing a bug, a failing test, an error or any other problem.
user-invocable: false
---

# Root cause

Fix the cause of a problem, not the place where it shows. A patched symptom leaves the fault in place, and it comes back somewhere else.

- Reproduce the problem first, and see it happen. A fix for a fault you never saw is a guess, and you can't tell whether it worked.
- Ask why, and ask again of each answer, until you reach something you can change so that the problem can't happen. "The value is null" is a symptom. Why it is null is the cause.
- Fix it there. Don't add a check, a retry, a default or a longer timeout where the symptom shows, and don't silence the error.
- Confirm the fix with the same reproduction: it failed before, and it passes now.
- If you can't reproduce it or can't reach the cause, say so. When only a workaround is possible, mark it as one, and record the cause that is still open.
