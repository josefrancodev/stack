---
name: principles-consistency
description: States the principle that work should match what already exists instead of opening an exception. Use when choosing between an existing pattern and a new way of doing something.
user-invocable: false
---

# Consistency

When there is already a way of doing something, do it that way. Each exception is one more thing every reader has to learn, and the next person copies it.

- Look first, and match the nearest example: the file, then the module, then the project, then the ecosystem.
- If two existing ways conflict, follow the one the docs endorse, or else the newer and more common one. Don't add a third.
- If a new way seems better, ask whether you would change every existing place to match. If yes, propose that as its own work. If no, use the existing way.
- Mention inconsistencies you find, and leave them unless asked.
- Break with the existing way when it is wrong or unsafe, or can't express the need. Keep the exception small, and state its reason where it sits.
