# Adopting it in an existing project

Move in steps that each leave the application working. A project whose structure serves it well may not be worth converting at all, so confirm that the user wants this before starting.

## Order of work

1. **Shape `app` and `shared` first.** Move the entry point, routing and global setup into `app`. Move code without business meaning into `shared`, one focused module at a time. These two give everything else a stable top and bottom.
2. **Sort the UI into `pages` and `widgets` in broad strokes.** Imports may still break the rule at this stage. Don't fix them yet.
3. **Fix the imports gradually.** Resolve one violation at a time. Where two pages need the same logic, extract an entity or a feature.

Along the way:

- Keep each step small enough to review and land on its own, with only moves and import updates in it. Change behaviour in separate commits.
- Give every slice its index as soon as it exists.
- Don't design the entities up front. Extract them when a second consumer needs the code.
- Old folders such as `components` or `utils` shrink as their contents move. Delete them when empty, and don't add to them.

## Checking the structure

An index file and a folder name enforce nothing, so use a linter where the project allows it.

[Steiger](https://github.com/feature-sliced/steiger) is the official linter. It reports imports that break the layer rule or bypass a public API, slices with one user, and layers with too many slices. Run it on the source folder with the project's package runner:

```bash
npx steiger ./src
```

Check its documentation for the current rules and configuration, since they change between versions. Add it to the project only if the user agrees, as it is a new dependency. Other ecosystems have their own import-boundary linters, and any that can express "may import only from the layers below, and only through the index" will do.

Without a linter, list the imports of each changed file and check both parts of that sentence by hand.
