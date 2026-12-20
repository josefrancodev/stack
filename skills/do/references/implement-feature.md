# Implement a feature

Add the behaviour in the way this project would have added it.

1. **Find the nearest example.** Look for a feature like this one that already exists, and follow its layout, naming, error handling and tests. Code that matches its surroundings is easier to review than better code in a new style.
2. **Build the thinnest slice that works end to end** first, then widen it. A slice that runs shows wrong assumptions early.
3. **Build what was asked.** No options, hooks or abstractions for needs that nobody has stated. They cost reading time now, and are usually wrong when the need arrives.
4. **Write the tests with the code,** for the behaviour a user would notice, including the failure cases.
5. **Reuse before you add.** Check for an existing helper before writing one. Add a dependency only when nothing in the project will do, unless the project forbids it, and name it in the output.
6. **Update what the change makes outdated:** docs, examples, configuration samples and types.

If the feature needs a structural change first, stop. That is a refactor, and it gets its own part before this one.
