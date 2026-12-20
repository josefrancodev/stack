# Fix a defect

Make the code do what was intended, with the smallest change that is correct.

1. **Reproduce it.** See the fault happen before you touch anything. If you can't reproduce it, log what you tried and carry on with the other parts. Fix it only if reading the code shows the cause, and mark that fix as unconfirmed in the output. A fix for a fault you never saw is a guess.
2. **Pin it with a test** that fails for the right reason, where the project has tests. It proves the fault, and later proves the fix.
3. **Find the cause.** Follow the fault back to where the wrong value or decision starts. A check added where the symptom shows hides the fault and leaves it for the next caller.
4. **Fix the cause** and nothing else. No tidying, renaming or reformatting on the way: they hide the fix in the diff and make it risky to revert.
5. **Look for the same fault nearby.** A mistake made once was often copied. Fix the copies that are clearly the same fault, and list the ones you are unsure about.
6. **Run the new test,** then go on to verify.

If the cause turns out to be a design problem that a small change can't fix, don't rewrite. Log it with the change you would propose, carry on with the other parts, and put it in the output for the user to decide.
