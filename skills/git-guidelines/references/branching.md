# Branching in detail

## Splitting large work

A feature that takes weeks still lands in pieces of a day or two:

- **Slice by step, not by layer.** Each branch leaves the trunk working: a refactor that makes room, then the new code path, then the switch to it.
- **Hide what isn't ready.** Put unfinished behaviour behind a feature flag or leave it unreachable, and land it anyway. Remove the flag in its own branch once the feature is on.
- **Change in two steps when others depend on the code.** Add the new form next to the old one, move the callers, then remove the old one.

If a branch has been open for more than a few days, say so and suggest how to split it.

## When work depends on an unlanded branch

Prefer to land the first branch, then start the second from the trunk. If that can't wait, branch from the first one and say so. Once the first has landed, move the second onto the trunk:

```bash
git fetch origin
git rebase --onto origin/main <first-branch> <second-branch>
```

## Releases and hotfixes

- **Release from the trunk.** Mark a release with a tag on the trunk commit, not with a branch.
- **Fix forward.** A production bug is fixed on a `fix/` branch from the trunk and released from there.
- **Release branches are the exception.** Create one only when an older version must keep getting fixes, name it `release/<version>`, and never develop on it. Land the fix on the trunk first, then copy it with `git cherry-pick -x <sha>`, so that the trunk never lacks a fix that a release has.

## Cleaning up

```bash
git fetch --prune                    # Drop references to branches deleted on the remote
git branch --merged origin/main      # Local branches that are safe to delete
git branch -d <branch>
git push origin --delete <branch>
```

A branch that was rebased or squashed before it landed doesn't count as merged, so `git branch -d` refuses it. Check that its changes are on the trunk with `git diff origin/main...<branch>`, then use `git branch -D`. Delete only branches that you created, and ask before deleting anyone else's.

## Renaming a branch

To fix a name that breaks the rules, before others use the branch:

```bash
git branch -m <old> <new>
git push origin -u <new>
git push origin --delete <old>
```

An open pull request doesn't follow a rename on every hosting service, so check it afterwards.

## Projects with another model

Some projects use `develop`, release branches or their own naming scheme. Follow the project, and mention the difference from these guidelines. Don't restructure its branches unasked.
