# When two slices need each other

A cross-import is an import between two slices of the same layer. The import rule forbids it, because it ties the two together: neither can change or be removed alone. Treat the urge to add one as a sign that a boundary is in the wrong place, and work through these options in order.

## 1. Merge them

If the two slices always change together, they are one slice. This is the usual answer for entities that were split too finely, such as `order` and `order-item`.

## 2. Move the shared part down

If both need the same logic or data, it belongs on a lower layer:

- business logic or data shapes → an `entities` slice
- code without business meaning → `shared`

Move only what is shared, not the whole slice.

## 3. Compose them from above

If one slice needs to show or trigger the other, let a higher layer connect them. The page or widget imports both, and passes one to the other as a parameter, a slot, a callback or an injected dependency.

```text
pages/product
├── imports features/add-to-cart
├── imports entities/product      (the card accepts an "actions" slot)
└── renders the card with the add-to-cart control in that slot
```

Neither slice imports the other, and each still works alone.

## 4. Last resort between entities: `@x`

Business concepts sometimes do refer to each other: a song has an artist. When merging makes no sense, an entity may publish a separate, explicit API for one named consumer:

```text
entities/
├── song/
│   ├── @x/
│   │   └── artist.ts     # What song exposes to artist, and nothing more
│   ├── model/song.ts
│   └── index.ts
└── artist/
    └── model/artist.ts   # Imports from "entities/song/@x/artist"
```

- Use it only in `entities`, and keep what it exposes minimal, usually types.
- Never make it mutual. If `artist` also exposes an `@x` for `song`, merge them.
- Say in the report that one was added, so that it gets reviewed.

## Signs of trouble

- An import that reaches into another slice's internal files
- Two slices importing each other
- A change in one slice breaking another on the same layer

Each one means going back to option 1.
