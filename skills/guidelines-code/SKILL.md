---
name: guidelines-code
description: Applies coding guidelines that hold in any language, and says which one to read for the code in hand. Use when writing, designing, refactoring or reviewing code in any language or framework.
user-invocable: false
---

# Code guidelines

Write code in which the compiler and the structure catch mistakes before a test or a user does.

Each guideline has its own file in `references/`. Read the files that match the code you are about to write or review, and not the others: the list grows, and most work touches only a few of them.

| When the code involves | Read |
| :--- | :--- |
| Sharing behaviour between classes or objects, or adding or extending a class hierarchy | [references/composition.md](references/composition.md) |
| Declaring functions, data structures or module interfaces, or reading data from outside the program | [references/static-types.md](references/static-types.md) |
| State, status fields, flags, optional fields or values that must obey a rule | [references/impossible-states.md](references/impossible-states.md) |
| Adding a file, a module or an import, or calling code in another part of the system | [references/boundaries.md](references/boundaries.md) |
| Business concepts, business rules or the names of types and operations | [references/domain-modelling.md](references/domain-modelling.md) |
| Adding or changing behaviour, fixing a bug, or writing or choosing tests | [references/test-driven-development.md](references/test-driven-development.md) |

When unsure whether a file applies, read it. Each one is short.

## How to apply them

These guidelines hold in any language, and each language has its own means for them. The project's own conventions win: read the code around the change first, and follow it where it differs. In a codebase built on inheritance or on dynamic types, a lone change in another style is harder to read than a consistent one. When a guideline doesn't fit the language or the project, apply its intent as far as the tools allow, and say where you departed from it.

## Gotchas

- **Don't rewrite existing code to fit.** Apply the guidelines to the code you write or were asked to change. Report what you find elsewhere, and leave it.
- **Don't apply a guideline from its title.** The file holds the reason and the limits, such as when inheritance is fine. Read it before you act on it.
