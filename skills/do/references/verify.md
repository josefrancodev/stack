# Verify

Find out whether the work is right, by evidence and not by reading it again and agreeing with yourself.

1. **Run the project's own checks,** as its docs or scripts define them: tests, linter, type check, build. Run all that the change could affect, not only the new test.
2. **Exercise the change itself.** Run the code path, call the endpoint or open the page, and look at the result. Passing tests show that the tests pass.
3. **Read the whole diff** against the rules, guidelines and principles loaded at the start, and against the request. Look for anything that wasn't asked for, and for leftovers such as debug output and commented-out code.
4. **Get a second pair of eyes** on anything larger than a few lines. If the tool has a reviewer agent or subagents, hand the diff to one that didn't write it, and give it the changes without your conclusions. A reviewer may end by telling you to ask the user which findings to fix. In this flow you decide: fix the ones that are about your change, and list the rest in the output, because a question here stops the work until the user is back.
5. **Record the result:** which checks ran, what each returned and what you could not check.

## When something fails

- Report it as it is. Don't call a part done with a failing or skipped check.
- Don't make a check pass by weakening it: no deleted tests, loosened assertions or disabled rules. If a check is wrong, say so and let the user decide.
- A failure that was there before your change is not yours to hide or to fix unasked. Confirm it fails without your change, and report it.
- Take the failure back to the route step as a new part.
