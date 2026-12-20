# Prepare the output

Tell the user where things stand, so that they can act without reading the whole session.

Write it in this order, and leave out a section that has nothing in it:

1. **The outcome,** in one or two sentences: what now works or what the answer is. If the goal was not reached, say that first.
2. **What changed:** the files, grouped by part, with one line each on why.
3. **How it was verified:** the checks that ran and their results, and what could not be checked.
4. **What is left:** parts not done, failures that remain, and bugs or ideas you found and left alone.
5. **Decisions made,** each with its reason, so the user can overrule one.
6. **Decisions for the user,** each as a question they can answer in a few words. This includes any irreversible action that is waiting for a yes.

Keep it plain. Use the user's words and the code's names, give file paths the user can open, and match the length to the size of the work. Don't describe the route you took unless it changes what the user should do next.

Change nothing at this stage. Don't commit, push or open a pull request unless the user asked for it.
