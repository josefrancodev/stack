---
name: guidelines-git
description: "Applies Git conventions for branches, commits and integration: short-lived feature branches in trunk-based development with lowercase kebab-case names, Conventional Commits messages with short subjects, atomic commits, and rebase-first merging that keeps history linear. Use whenever starting work on a task, creating, naming or cleaning up a branch, committing, writing or fixing a commit message, splitting changes into commits, updating a branch, rebasing, merging, squashing, handling a diverged branch or preparing a pull request, even if the user only says start on this, commit this or merge it."
---

# Git guidelines

Produce a history that reads as a straight line of small, self-explanatory commits. Someone should be able to skim the log to see what changed, and revert or cherry-pick any one commit safely.

A project's own conventions win. Check its contributing guide and `git log --oneline -20` first, and reuse the scopes it already has.

## Branches

Work follows trunk-based development: one trunk that is always releasable, and short-lived feature branches that land on it within a day or two. Long-lived branches drift from the trunk, and the drift turns into conflicts and risky merges.

### Start from the trunk

The trunk is `main`. Legacy projects may still call it `master`: use what the project has, and don't rename it. Find it with `git symbolic-ref --short refs/remotes/origin/HEAD` if unsure.

Start each piece of work on a new branch from the latest trunk:

```bash
git fetch origin
git switch -c feat/date-filters origin/main
```

Committing straight to the trunk is fine when it is a conscious choice in a small or personal project, where a branch and a review would add ceremony and no safety. Do it when the user asks for it, or when the project's history shows that it works that way, and still keep every commit atomic and the trunk working. Otherwise use a branch, and never commit to the trunk just because it happens to be checked out.

Don't create `develop`, release or other long-lived branches, and don't branch from another feature branch unless the work truly depends on it.

### Name the branch

```text
<type>/<optional work item id>-<short-description>
```

- Lowercase and kebab-case, always: letters, digits and hyphens, with one `/` after the type. No uppercase, underscores, spaces or dots, because they behave differently across systems and tools.
- **Type:** the commit type of the main change, such as `feat`, `fix`, `docs`, `refactor` or `chore`.
- **Description:** two to five words on the outcome, not the activity: `fix/expired-token-refresh`, not `fix/bug` or `fix/johns-changes`.
- **Work item:** if there is one, put its ID first: `feat/482-date-filters`, `fix/zei-529-work-cards`.

### Keep the branch short-lived

- One branch does one thing. If a second task turns up, it gets its own branch from the trunk.
- Keep it small enough to review in one sitting. Split large work into steps that each land separately, and hide unfinished behaviour behind a flag instead of keeping the branch open.
- Rebase onto the trunk at least daily, as described under "Integrating branches", so that conflicts stay small.
- Delete the branch once it has landed, locally and on the remote.

## Commits

### Make each commit atomic

A commit holds one logical change, and the project still builds and passes its tests after it. That is what makes reverting, bisecting and reviewing work.

- Split unrelated changes into separate commits: a fix, a refactor and a docs update are three commits, even when they were written together.
- Keep refactoring and formatting apart from behaviour changes, so that the behaviour change stays readable.
- Keep a change together with its tests and the docs it makes outdated.
- Order commits so that each one works without the ones after it.

Run `git status` and `git diff` before staging, and stage by path. Never use `git add -A` or `git add .` without reading what they would include. If one file mixes two changes, see [references/commits.md](references/commits.md) for how to split it without an interactive prompt.

### Write the message

Follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/):

```text
<type>(<optional scope>)<optional !>: <subject>

<optional body>

<optional footers>
```

- **Type:** `feat` for a new capability and `fix` for a bug fix. Otherwise `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `style`, `chore` or `revert`. If two types fit, the commit is probably not atomic.
- **Scope:** the area changed, as a noun the project already uses. Write it in lowercase, and in kebab-case if it has more than one word: `feat(date-filters)`, not `feat(dateFilters)` or `feat(date_filters)`. Leave it out if nothing fits.
- **Subject:** say what the commit does, in the imperative ("add", not "added" or "adds"), all in lowercase and without a full stop. Only names that are spelled otherwise keep their spelling, such as `legacyMode`, `README` or `API`. Aim for 50 characters for the whole first line and never exceed 72, because logs and review tools cut it off. Describe the change, not the activity: `fix(auth): reject expired refresh tokens`, not `fix: fix bug` or `fix: update auth.ts`.
- **Body:** add one only when the subject can't carry the reason. Explain why the change was needed and anything surprising about it. The diff already shows how. Leave a blank line after the subject, and wrap at 72 characters.
- **Work item:** when the commit relates to a work item, such as an issue or a ticket, reference it in a footer and never in the subject. Use `Refs: #<id>`, or `Closes: #<id>` when the commit finishes it. That keeps IDs out of generated changelogs, and hosting services still link them. Don't invent an ID.
- **No emojis:** never put an emoji anywhere in a commit message, including the body and the footers, even if the project's older commits have them. They break searching and tooling, and add nothing that the type doesn't say.
- **Breaking change:** add `!` before the colon, and a `BREAKING CHANGE: <what breaks and what to do>` footer.
- **Footers:** one per line, after a blank line, as `Token: value`.

Example:

```text
feat(api)!: require an API key on the search endpoint

Anonymous search made it impossible to rate-limit abusive
clients, which caused two outages this month.

BREAKING CHANGE: requests to /search without an X-Api-Key
header now return 401. Create a key in the dashboard.
Closes: #482
```

Most commits need only the first line.

## Integrating branches

History stays linear, so rebase by default and create no merge commits.

### Update a branch

Replay the branch on top of the latest target, instead of merging the target into it:

```bash
git fetch origin
git rebase origin/main
```

Pull with `git pull --rebase` for the same reason.

### Tidy the branch before it lands

Each commit that lands should meet the rules above. Fold "wip", "fix typo" and review-fix commits into the commits they belong to. See [references/rebasing.md](references/rebasing.md) for how to do it without an interactive editor.

### Land the branch

1. Rebase it onto the latest target, then run the tests, because a rebase can break code without a conflict.
2. Fast-forward the target: `git merge --ff-only <branch>`. If Git refuses, the branch is behind, so rebase again. Don't fall back to a merge commit.
3. On a hosting service, use "Rebase and merge". Use "Squash and merge" only when the branch is one logical change whose commits aren't worth keeping, and give the squashed commit a proper message.

### Rewrite history safely

Rebasing replaces commits, so it is only safe where nobody else builds on them.

- Rebase only branches that you own. If others share the branch, ask before rewriting it.
- Never rewrite `main` or another shared branch. Undo a commit there with `git revert`.
- After rebasing a pushed branch, push with `git push --force-with-lease`. A plain `--force` can delete someone else's work.

## Gotchas

- `git rebase -i`, `git add -p` and `git commit` without `-m` open an editor or a prompt, which hangs an agent. Use the non-interactive forms in the reference files.
- A message with a body needs real line breaks. Pass several `-m` flags, or use `git commit -F <file>`.
- When a rebase stops on a conflict, resolve it, `git add` the files and run `git rebase --continue`. Don't commit in the middle of it. `git rebase --abort` returns to the start.
- A project that merges with merge commits on purpose keeps doing so. Follow it, and mention the difference.

## More detail

- Read [references/branching.md](references/branching.md) when splitting large work, releasing or hotfixing, cleaning up old branches, or working in a project that uses another branching model.
- Read [references/commits.md](references/commits.md) when choosing between types, splitting one file into several commits, or fixing a commit that was already made.
- Read [references/rebasing.md](references/rebasing.md) when tidying a branch, resolving rebase conflicts, or recovering from a rebase that went wrong.
