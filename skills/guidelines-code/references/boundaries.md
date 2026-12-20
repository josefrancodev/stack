# Respect the layers and boundaries of the architecture

The repository's architecture decides where code lives and what it may import. Find that decision before you add a file or an import: read the architecture docs, the decision records, the instruction files, the lint rules for imports and the layout of the code nearest the change.

- Put new code in the layer that its responsibility belongs to, and not in the one that is closest to hand.
- Import only in the allowed direction, and only through a module's public entry point. Don't reach into another module's internals.
- When a dependency is needed in the forbidden direction, invert it: the inner layer declares the interface, and the outer layer implements it and passes it in.
- If the right change seems to need a rule broken, don't break it. Make the change within the rules where there is a way, carry on with the rest and report the conflict. Don't add an exception or disable the lint rule: one shortcut becomes the example that the next change copies.
- If the repository defines no architecture, follow the structure that its code already shows, and don't introduce one unasked.
