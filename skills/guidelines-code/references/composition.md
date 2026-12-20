# Prefer composition to inheritance

Build behaviour by combining small parts: pass a collaborator in, wrap a value or implement a narrow interface. Inheritance ties a class to every detail of its parent, so a change in the parent reaches each subclass, and a second axis of variation needs a subclass for every combination.

- Reuse code through a function or a part that the object holds, not through a base class.
- Depend on an interface that names the few operations you need, and let the caller supply the implementation.
- Inherit only when the framework requires it, or when the subtype can stand in for the parent everywhere and the hierarchy stays one level deep.

```text
Avoid:  CsvReport extends Report, PdfReport extends Report, EmailedPdfReport extends PdfReport
Prefer: Report holds a Formatter and a Delivery, each chosen by the caller
```
