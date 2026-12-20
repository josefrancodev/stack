# Prefer static types

Give every value a type that a tool checks before the code runs. A type is documentation that can't go out of date, and it turns a class of runtime failures into errors at build time.

- In a language with optional types, annotate public functions, data structures and module boundaries first, and turn on the strict mode if the project allows it.
- Don't switch the checker off: no catch-all types, unchecked casts or suppression comments to make an error go away. If one is unavoidable, keep it at a boundary, and say why on the same line.
- Data from outside the program, such as a request, a file or an environment variable, has no type yet. Parse it once at the boundary into a typed value, as [impossible-states.md](impossible-states.md) describes.
- In a language with no type checker, keep the same discipline with the tools it has: validate at the boundary, and give each kind of data one named constructor.
