---
name: principles
description: Indexes the principles, which are the broad values that guide judgement where no rule or guideline applies, and says which principles skill to load for each kind of work. Use when another skill asks for the principles, or when the user asks which principles apply.
user-invocable: false
---

# Principles

A principle is a broad value that helps you choose when no rule or guideline settles the question. The repository's own instructions come first, then rules, then guidelines, then principles.

Load only what matches the work, and any other installed skill whose name starts with `principles-` and whose description matches it.

| When the work involves | Load |
| :--- | :--- |
| A choice between deciding yourself and stopping to ask the user | `principles-autonomy` |
| A choice between the way something is already done and a new way | `principles-consistency` |
| A bug, a failing test, an error or any other problem to fix | `principles-root-cause` |
| Designing or choosing a solution, or adding an abstraction, option, layer or dependency | `principles-simplicity` |
| Calling work done, reporting a result or stating a conclusion | `principles-verification` |

Weigh principles, don't enforce them. Name the principle when it decided something the user might have chosen differently.
