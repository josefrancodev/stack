# Curated community skills

A short list of skills that don't come from a technology's own maintainers, but are trusted enough to recommend. It is kept by hand and grows slowly. Nothing outside this list is recommended as a community skill.

Offer an entry only when the repository is the kind it suits. Show it under its own heading, "Community, curated", apart from the official skills, and ask before installing, as for any other.

## superpowers

- **What it is:** a software development method for coding agents, built from composable skills: brainstorming, writing plans, test-driven development, systematic debugging, code review and finishing a branch.
- **Publisher:** Jesse Vincent and the Prime Radiant team. MIT licence.
- **Source:** <https://github.com/obra/superpowers>
- **Suits:** software repositories, where code is written, tested and reviewed.
- **Doesn't suit:** repositories of documentation, content, data or configuration only, where its development workflow has nothing to act on.
- **Install:** as a plugin, with the command its readme gives for the agent in use. For example, in Claude Code: `/plugin marketplace add obra/superpowers-marketplace`, then `/plugin install superpowers@superpowers-marketplace`. It documents no `npx skills` route.
- **Tell the user before installing:**
  - It adds a session-start step that makes the agent check for a relevant skill before each task. That changes how every session behaves, not only when a skill is called.
  - It brings its own workflow for plans, branches and commits. Where the repository's own instructions differ, those should win, so say which will apply.
  - Its brainstorming companion loads a logo from the project's site, which reveals the installed version. `SUPERPOWERS_DISABLE_TELEMETRY` turns that off.
- **Checked:** 2026-12-14.

## Adding an entry

Add one only when it has earned its place: it has been used on real work, it is actively maintained, and no official skill covers the same ground.

Each entry needs:

- **What it is**, in one sentence.
- **Publisher** and licence.
- **Source**, as a link.
- **Suits** and **Doesn't suit**, by kind of repository.
- **Install**, pointing to the source's own instructions.
- **Tell the user before installing**: anything it does beyond adding skills, such as hooks, session-start behaviour, network calls or changes to instruction files.
- **Checked**, as a date.

Before adding or re-checking an entry, read its source: confirm that it is still maintained, that the install steps still hold, and that nothing new needs a warning. Remove an entry that has been abandoned or superseded.
