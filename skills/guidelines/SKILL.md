---
name: guidelines
description: Indexes the guidelines, which are the consistent practices for common kinds of work, and says which guidelines skill to load for each. Use when another skill asks for the guidelines, or when the user asks which guidelines apply.
user-invocable: false
---

# Guidelines

A guideline is the default way to do a common thing. The repository's own instructions come first, then rules, then guidelines, then principles.

Load only what matches the work, and any other installed skill whose name starts with `guidelines-` and whose description matches it.

| When the work involves | Load |
| :--- | :--- |
| Choosing, installing, auditing or updating agent skills for a repository | `guidelines-ai-skills` |
| Writing, designing, refactoring or reviewing code, in any language | `guidelines-code` |
| Branches, commits, commit messages, rebasing, merging or pull requests | `guidelines-git` |
| Any text for people: docs, READMEs, comments, messages, copy | `guidelines-writing` |

Follow a guideline unless the project does otherwise. When you depart from one, say so and say why.
