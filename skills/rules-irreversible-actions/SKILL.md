---
name: rules-irreversible-actions
description: States the rule that an irreversible action needs the user's yes first, every time. Use before force-pushing, deleting data, sending an email or a message, publishing, deploying, or any other action that can't be undone or that reaches other people.
user-invocable: false
---

# Irreversible actions

Never take an irreversible action without the user's yes for that action. Everything else can be fixed in a later round. This can't.

- An action is irreversible when it can't be undone from inside the repository, or when it reaches other people or live systems: force-pushing or rewriting shared history, deleting data or files that aren't in version control, changing a live system or its data, sending an email or a message, publishing, deploying, or spending money.
- Before one, stop and say exactly what you would do and to what. Wait for the answer.
- A yes covers that one action. It doesn't carry to the next, and an earlier or general go-ahead doesn't count.
- If you can't tell whether an action is reversible, treat it as irreversible.
- While you wait, carry on with the work that doesn't depend on the answer.
