# The README

Read this when revising or writing the README. The skeleton is in [assets/README.md.tmpl](../assets/README.md.tmpl).

A visitor decides in a few seconds whether the project is for them, then wants to try it. The structure below serves those two steps in that order, and folds away what only some readers need.

## The pattern

1. **A centred header.** The project's name, then one bold line that says what it is and who it is for. A second line is allowed when there is a fact worth adding. No slogan.
2. **Badges,** under the tagline. See "Badges".
3. **A bar of links** to the main sections, separated by `·`. Three to five links.
4. **A horizontal rule,** then the content.
5. **Install or quick start first.** The exact commands, in code blocks that can be copied, with what the reader needs beforehand.
6. **Usage:** the shortest example that does something real.
7. **What's inside or how it works:** a table, one line per part.
8. **Contributing:** one or two sentences and a link to the contributing guide.
9. **Licence, last:** one line with the licence, linked to the file, and the copyright owner.

Adapt the middle to the project. A library needs an API example, a command-line tool needs its commands, an application needs a screenshot the user supplies. Keep the first five and the last two.

## Tools for structure

- **A table** when the reader compares options along the same columns, such as install methods per platform. Not for a single column of facts.
- **A collapsed block** for detail that most readers skip: updating, uninstalling, troubleshooting, a full folder tree. Leave a blank line after the opening `<br>` so the Markdown inside renders.

  ```html
  <details>
  <summary><b>Update</b></summary>
  <br>

  Content here.

  </details>
  ```

- **An alert** for the one thing a reader mustn't miss. At most one or two in the file, or they stop being read.

  ```markdown
  > [!TIP]
  > Pick one way to install, so the tool isn't found twice.
  ```

  The kinds are `NOTE`, `TIP`, `IMPORTANT`, `WARNING` and `CAUTION`.
- **A code block with its language,** for every command and example.
- **Headings in sentence case,** and no deeper than three levels.

The centred header, collapsed blocks and alerts render on GitHub. On a host that doesn't render them, use a plain title and tagline, ordinary sections and block quotes.

## Badges

A badge is a claim, so each one must be true and must link to its proof.

- Add one only for something that exists: a CI workflow in the repository, the licence the user chose, a package that is published, a documentation site.
- Three or four at most. Leave out vanity counts and anything that shows "unknown" or "failing" at the time of writing.
- Don't add a badge for a service the project doesn't use.

## Rules for a revision

- **Keep every fact.** List each command, link, option, name and number in the current README before you start, and check them off afterwards. If you want to drop one, put it in the list of removals for the user to approve.
- **Invent nothing.** No features, benchmarks, screenshots, testimonials or roadmap that the repository or the user didn't give you. Where content is missing, ask, or leave the section out.
- **Check what you keep.** A command that no longer exists in the repository is a finding to report, not a line to carry over.
- **Plain prose.** The structure does the work. Use the guidelines-writing skill for the wording if it is available.
- **Emojis only as marks in a table,** such as a tick for "supported". Not in headings, lists or prose.
- **Match the repository's spelling:** "Licence" or "License", as the rest of its documents use.
- **Relative links** to files in the repository, so they work on forks and branches.

## What makes a README thin

Report these in the audit:

- It doesn't say what the project is in its first lines.
- It has no install or usage steps, or steps that can't be copied and run.
- It is a framework's default file, or has placeholder text.
- It has a wall of text with no headings, or headings with nothing under them.
- It states no licence, or one that differs from the `LICENSE` file.
- Its links or images are broken.
