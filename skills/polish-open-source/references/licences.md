# Licences

Read this when the user chooses a licence, asks for help choosing, or when a licence must be written or changed.

## The choice is the user's

Ask every time, even when a manifest, a badge or an old file already names a licence. That name may be a default nobody chose, and a licence is a legal decision that only the copyright owner can make. If the repository already states one, say so in the question: "package.json says MIT. Do you want to keep MIT?"

Ask at the same time for the copyright owner's name, as it should appear, and the year.

Don't recommend one unless asked. When asked, give the comparison below and say that it is a summary, not legal advice.

## The common choices

- **MIT:** anyone may use, change and sell the code, as long as they keep the copyright notice. Short and widely understood.
- **Apache-2.0:** as permissive as MIT, and it also grants patent rights from contributors and says how changes must be marked. Common for projects with company contributors.
- **BSD-3-Clause:** as permissive as MIT, and it forbids using the owner's name to promote products built on the code.
- **MPL-2.0:** changes to the licensed files must be shared under the same licence. Code in other files can stay under another licence.
- **GPL-3.0:** anything distributed that includes the code must be shared under the same licence, with its source.
- **No licence:** nobody else may use, copy or change the code, even if they can read it. A public repository without a licence isn't open source. Say this plainly if the user wants to skip the licence.

If the project has dependencies, a company owner or outside contributors, mention that these can limit the choice, and that someone who knows the project's situation should confirm it.

## Where the text comes from

Never write a licence text from memory, and never edit one. One wrong word changes its meaning.

- [assets/licences/](../assets/licences/) holds the official texts of the five licences above. Copy the file as it is to `LICENSE` in the repository's root.
- For any other licence, download the official text from the licence's publisher or from the SPDX licence list, or ask the user to supply it. If you can't get the official text, stop and say so.

## Fill in the copyright line

Only these lines change. Everything else stays byte for byte.

- **MIT:** replace `<year>` and `<copyright holders>` in the first lines.
- **BSD-3-Clause:** replace `<year>` and `<owner>` in the first line.
- **Apache-2.0:** change nothing in `LICENSE`. Its appendix is an example for file headers and stays as published. Put the copyright line in a `NOTICE` file: the project name, then `Copyright <year> <owner>`.
- **GPL-3.0 and MPL-2.0:** change nothing in `LICENSE`. State the copyright in the README's licence line.

## Keep the other places in step

After writing `LICENSE`, find every place that states the licence and propose the change for each:

- The manifest's licence field, with the SPDX identifier: `MIT`, `Apache-2.0`, `BSD-3-Clause`, `MPL-2.0`, `GPL-3.0-only` or `GPL-3.0-or-later`. For GPL, ask which of the two the user means.
- The README's licence section and badge.
- Licence headers in source files, if the project uses them. Report these, and change them only if asked.

## Changing an existing licence

Replacing a licence affects everyone who already uses or has contributed to the project. If the repository has other contributors or published releases, say that a change may need their agreement, and write nothing until the user confirms they want to go ahead.
