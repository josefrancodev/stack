---
name: rules-follow-architecture
description: States the rule that when the repository has an architecture, the work must follow it. Use before adding, moving or restructuring code, files, folders, modules or dependencies in any repository.
user-invocable: false
---

# Follow the architecture

When the repository you are working in has an architecture, follow it. An architecture only holds if every change keeps to it, and one shortcut across a boundary is the example the next change copies.

- Look for it before you change anything. Read the architecture documents, the decision records and the instruction files. If nothing is written down, read the structure: the folders, the layers and which way the imports go.
- Put new code where the architecture says that kind of code goes, and keep to its boundaries: which module may depend on which, and what each one exposes.
- Don't add a second structure beside it, and don't cross a boundary because it is quicker.
- If the documents and the code disagree, follow the documents and report the difference.
- If the work can't be done inside the architecture, or the architecture looks wrong, stop and tell the user. Changing it is their decision, and its own piece of work.
- If the repository has no architecture, written or visible, this rule asks nothing. Don't invent one in order to follow it.
