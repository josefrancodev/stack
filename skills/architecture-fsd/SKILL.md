---
name: architecture-fsd
description: "Structures client-side applications with Feature-Sliced Design: layers, slices and segments, the downward import rule, public APIs and the pages-first approach. Use whenever creating, organising, reviewing or refactoring the source tree of a frontend or client app, deciding where a component, store, request, type or helper should live, adding a page, feature, entity or widget, fixing imports between modules, or migrating a project to FSD, even if the user only asks where to put this or to add a screen, in any framework."
---

# Feature-Sliced Design

Organise a client-side application so that code is easy to find, and a change in one place can't break an unrelated one. This follows [Feature-Sliced Design](https://feature-sliced.design/) 2.1, and applies to any language, UI framework or state manager.

Use it for applications. It doesn't fit libraries or backend code. In a project that already has another structure, follow that structure and don't convert it unasked.

## The three levels

```text
src/
├── app/                  # Layer
├── pages/
│   └── order-history/    # Slice: named after what it means to the product
│       ├── ui/           # Segment: named after its technical purpose
│       ├── api/
│       └── index.ts      # Public API of the slice
├── widgets/
├── features/
├── entities/
└── shared/
    ├── ui/               # No slices here: segments directly
    └── lib/
```

**Layers** are fixed. From top to bottom:

| Layer | Holds |
| :--- | :--- |
| `app` | What makes the application run: entry point, routing, providers, global styles |
| `pages` | Whole pages or screens, one slice per page |
| `widgets` | Large, self-contained blocks of UI that several pages reuse |
| `features` | User interactions that several pages reuse, such as "add to cart" |
| `entities` | Business concepts that the product works with, such as `user` or `order` |
| `shared` | Reusable code with no knowledge of the business: UI kit, API client, helpers |

Use only the layers the project needs. Most start with `app`, `pages` and `shared`. Don't invent layers, and don't use `processes`, which is deprecated.

**Slices** divide a layer by business meaning. Their names come from the product, in kebab-case. `app` and `shared` have no slices.

**Segments** divide a slice, or `app` and `shared`, by technical purpose:

- `ui`: components, styles and formatting for display
- `api`: requests to the backend, with their data types and mappers
- `model`: data shapes, state, validation and business logic
- `lib`: helper code that the rest of the slice needs
- `config`: configuration and feature flags

Name a segment for why its code exists, not for what kind of file it holds. `components`, `hooks`, `types` and `utils` say nothing about purpose, and become dumping grounds.

## The import rule

Code in a slice may import only from layers strictly below its own.

- A page may import widgets, features, entities and shared. An entity may import only shared.
- Slices on the same layer never import each other: a page can't import another page, nor a feature another feature.
- `shared` imports nothing from above. Within `app` and within `shared`, segments may import each other.

This one rule is what keeps slices independent, so that a slice can be changed, moved or deleted by looking only at what sits above it. When two slices seem to need each other, read [references/cross-imports.md](references/cross-imports.md) before adding the import.

## Public API

Each slice has one index file that re-exports what other code may use. The rest of the slice is private, so it can be reorganised freely.

- From outside a slice, import only its index: `pages/order-history`, never `pages/order-history/ui/order-list`.
- Inside a slice, use relative paths to the actual file. Importing your own index creates import cycles.
- Between slices and layers, use absolute paths, through the project's alias if it has one.
- List each export by name. `export *` leaks internals and hides what the slice offers.
- In `shared`, give each segment its own index, or each component in `shared/ui`, so that importing a button doesn't load everything.

## Pages first

Start from the page. Put its UI, requests, state and logic in the page's own slice, and stop there if nothing else needs them.

Move code down only when a second consumer actually appears:

1. A second page needs the same business logic or data: move it to an `entities` slice.
2. A second page needs the same interaction: move it to a `features` slice.
3. A second page needs the same large block of UI: move it to a `widgets` slice.
4. It has nothing to do with the business: move it to `shared`.

Extracting early creates slices with one user. They add indirection, and bury the slices that matter.

## Where does this go?

Ask in this order, and stop at the first yes:

1. Does it start or wire up the whole application? → `app`
2. Is it free of business meaning, such as a button, a date helper or the HTTP client? → `shared`
3. Does only one page use it? → that page's slice, in the matching segment
4. Is it a business concept, with its data shape, rules, requests or display? → `entities/<concept>`
5. Is it something the user does, reused across pages? → `features/<action>`
6. Is it a large composed block of UI, reused across pages? → `widgets/<block>`

Then pick the segment by purpose. A request goes in `api`, a store or a validation rule in `model`, and a component in `ui`.

## Workflow

- [ ] 1. Read the existing tree first: which layers exist, how slices are named, and how imports are written. Match it.
- [ ] 2. Place new code with the questions above, in the lowest layer that makes sense, and no lower.
- [ ] 3. Export what others need from the slice's index, by name.
- [ ] 4. Check every import that was added or changed: it points to a layer below, and goes through an index.
- [ ] 5. Run the project's architecture linter if it has one, then its tests. Fix what they report and run them again.

## Gotchas

- **The names swap easily.** A slice is the folder with the business name, such as `entities/user`. A segment is `ui`, `api`, `model`, `lib` or `config` inside it. Some projects use them the other way round in their own docs: follow the definitions here.
- **A page's main block is not a widget.** If one page uses it, it stays in that page. The same goes for a feature with one user.
- **`shared` is not a junk drawer.** Nothing there may know about the business or import from above. Give each helper a focused folder in `shared/lib`, such as `shared/lib/date`, not a growing `utils` file.
- **Don't multiply entities.** Create one when a business concept is truly reused. Many tiny entities soon need each other, which the import rule forbids.
- **Framework folders can clash with layer names.** If the framework reserves `app/` or `pages/` for routing, keep its route files as thin re-exports of the page slices, and follow how the project already resolves the clash.
- **An index file enforces nothing.** Editors auto-import deep paths. Check the imports yourself.

## More detail

- Read [references/layers.md](references/layers.md) when unsure what belongs in a layer, or which segments `app` and `shared` usually have.
- Read [references/cross-imports.md](references/cross-imports.md) when two slices on the same layer need each other.
- Read [references/adopting.md](references/adopting.md) when moving an existing project to this structure, or setting up a linter for it.
