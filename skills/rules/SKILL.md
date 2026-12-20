---
name: rules
description: Indexes the rules, which are the non-negotiables that work must never break, and says which rules skill to load for each kind of work. Use when another skill asks for the rules, or when the user asks which rules apply.
user-invocable: false
---

# Rules

A rule is a non-negotiable: it holds every time. The repository's own instructions come first, then rules, then guidelines, then principles.

Load what matches the work, and any other installed skill whose name starts with `rules-` and whose description matches it. What the repository's instruction files forbid or require counts as rules too.

| When the work involves | Load |
| :--- | :--- |
| Adding, moving or restructuring code, files, modules or dependencies | `rules-follow-architecture` |
| Any work that could end in an action that can't be undone or that reaches other people | `rules-irreversible-actions` |

If the work can't be done without breaking a rule, stop and tell the user which rule and why. Only the user can lift a rule, and only for the case they name.
