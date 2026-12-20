# Route

Pick one route for the next part of the plan. The route decides how careful to be and about what, so choose by what changes for someone who uses the code.

| Ask | If yes | Route |
| :--- | :--- | :--- |
| Does the user want to know something, with nothing changed? | Question | `explain.md` |
| Does the code do something other than what was intended? | Defect | `fix-defect.md` |
| Should the code do something it doesn't do yet? | Feature | `implement-feature.md` |
| Should the code do the same, with a different shape? | Structural change | `refactor.md` |

## When it isn't clear

- **Bug or intended?** Decide from tests, docs and history. If they don't settle it, take the reading the request implies, keep the change small enough to revert in one step, and put the assumption in the output. Fixing intended behaviour breaks whoever relies on it, so the user must be able to see and undo the call.
- **More than one route.** Split the part. Order: the smallest fix first, then the refactor that makes room, then the feature. Each is verified before the next starts.
- **A fix that needs a refactor.** Make the smallest fix that is correct, and offer the refactor as a later part. Refactor first only when no correct small fix exists.
- **None of them fits**, as with docs, configuration or a dependency update. Follow `implement-feature.md` and scale its steps to the size of the change.
- **Back here after a failed verification.** Route what failed, not the whole part again. Most failures are defects.
