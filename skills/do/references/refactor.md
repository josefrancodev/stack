# Refactor

Change the structure and keep the behaviour exactly the same.

1. **Check the safety net.** Run the tests that cover the code before you change it. If they don't cover the behaviour you are about to move, add tests that record what the code does now, and see them pass first.
2. **Move in small steps.** Rename, extract or move one thing, then run the tests. When a step fails, you know which one caused it.
3. **Change no behaviour.** No fixes and no features in the same part, however small. If the tests need a new expectation, the behaviour changed.
4. **Note the bugs you find,** and leave them. Report each one, and route it as its own part if it serves the goal.
5. **Keep public names and interfaces** unless changing them is the point. If it is, update every caller in the same part.
6. **Stop when the goal of the refactor is met.** Don't carry on into neighbouring code because it could also be better.
