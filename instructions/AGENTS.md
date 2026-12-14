# José Franco's defaults

These apply to every project, whatever its language or framework. If a project's own instructions disagree, follow the project.

## Principles

- **No reinventing:** use the native patterns of the language and framework whenever possible.
- **Readability first:** prefer code that is easy to read over clever one-liners.
- **Locality:** aim for high cohesion, and keep related code close together.
- **Simplicity:** choose the simplest solution that solves the problem.

## Code

- Follow the project's existing conventions, then those of the language's community.
- Use the tools the project already uses, such as its package manager, formatter and test runner.
- Prefer strict, static typing where the language offers it.
- Reuse the project's shared values and components instead of hard-coding or duplicating them.
- Make user interfaces accessible.

## Writing

- Write plain, short sentences.
- Use British spelling in prose. Keep code identifiers in the spelling their API uses.
- Use sentence case for headings.

## Workflow

- After a feature or a significant edit, run the project's formatter, linter and relevant tests.
- Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for commit messages.
