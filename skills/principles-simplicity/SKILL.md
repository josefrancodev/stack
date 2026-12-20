---
name: principles-simplicity
description: States the principle that the simplest solution that meets the need is the right one, and that added complexity is a trade-off to name. Use when designing or choosing a solution, or adding an abstraction, option, layer or dependency.
user-invocable: false
---

# Simplicity

"Simplicity is the ultimate sophistication." Choose the simplest solution that meets the need. Complexity is paid for on every read, so when you add some, say what it buys.

- Build what the need asks for, and try the boring option first: a function before a framework, the standard library before a dependency.
- Simple means fewer things to hold in mind, not fewer lines.
- Wait for the second real case before you abstract or add an option.
- Ask whether deleting something solves the problem before you add anything.
- Add complexity only for a need that is real and present, such as a measured limit or a security requirement. Then state the trade-off where it lives and to the user: what it buys, what it costs, and why the simpler option wasn't enough.
