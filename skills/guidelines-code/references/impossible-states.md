# Make impossible states impossible to compile, whenever possible

Shape the types so that a state the program must never be in can't be written down. A state that can't be built needs no check and no test, and the compiler points at every place that a new state affects.

- Replace a group of flags and optional fields with one type that has a variant per real state, each holding only the data that exists in that state.
- Handle every variant, and let the compiler check that none is missing: no catch-all branch that would swallow a new variant. Where the language doesn't check this, add a default branch that fails loudly.
- Give a value with a rule its own type, built only by a function that checks the rule. Code that receives the type doesn't check again.
- Prefer "parse" to "validate": a parser returns a narrower type as proof, while a validator returns a yes that the next function can't see.

```text
Avoid:  { loading: boolean, data?: Order, error?: string }
        allows loading with an error, and neither data nor error
Prefer: Loading | Loaded { data: Order } | Failed { error: string }
```

Do this wherever the language allows it. Where it can't express a rule in its types, enforce the rule in one constructor and keep the raw representation private.

## Gotchas

- **Choose the simplest type that rules the bad state out.** Two types can forbid the same state, and the one that is quicker to read is the better one.
- **A wrapper type with a public constructor proves nothing.** If any code can build an `Email` from any string, the type is only a label. Keep one checked way in.
