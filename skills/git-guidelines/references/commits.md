# Commits in detail

## Choosing a type

| Type | Use it when the commit |
| :--- | :--- |
| `feat` | adds or extends something a user of the code can do |
| `fix` | corrects behaviour that was wrong |
| `docs` | changes only documentation or comments |
| `refactor` | restructures code without changing behaviour |
| `perf` | makes something faster or lighter without changing behaviour |
| `test` | adds or corrects tests only |
| `build` | changes the build system or dependencies |
| `ci` | changes CI configuration |
| `style` | changes formatting only |
| `chore` | does maintenance that fits none of the above |
| `revert` | reverts an earlier commit |

When in doubt between `feat` and `fix`: if it never worked, it is a `feat`. If it worked wrongly, it is a `fix`. A dependency bump that fixes a bug for users is a `fix`, and a routine bump is `build`.

## Subjects: before and after

| Instead of | Write |
| :--- | :--- |
| `fix: fixed the bug with login` | `fix(auth): accept emails with uppercase letters` |
| `feat: changes to the cart` | `feat(cart): show the delivery estimate per item` |
| `chore: updates` | `build: upgrade vite to 7` |
| `refactor: refactor user service and fix null check` | two commits, one `refactor` and one `fix` |
| `feat(userProfile): Add Avatar Upload ✨` | `feat(user-profile): add avatar upload` |
| `fix(cart): [#317] round totals` | `fix(cart): round totals to whole cents`, with a `Refs: #317` footer |

## Splitting one file into several commits

`git add -p` needs a prompt. Without one, stage part of a file by applying a patch to the index:

```bash
git diff path/to/file > /tmp/full.patch
# Copy it, and delete the hunks that don't belong to the first commit.
git apply --cached /tmp/first.patch
git diff --cached   # Check that only the intended change is staged
git commit -m "fix(auth): reject expired refresh tokens"
```

If the hunks are too entangled to separate, set the file aside with `git stash`, make the first change again by hand, commit it, and then restore the rest with `git stash pop`.

After splitting, check that the project builds at each commit, not only at the last one.

## Fixing a commit that exists

- **The last commit, not pushed:** `git commit --amend -m "<new message>"`, or stage the missing change and run `git commit --amend --no-edit`.
- **An older commit on your branch:** commit the correction with `git commit --fixup <sha>`, then fold it in as `rebasing.md` describes.
- **A commit on a shared branch:** leave it. Add a new commit, or use `git revert <sha>`.

## Reverts

Use `git revert <sha>`, which writes the subject for you. Change it to the `revert:` type and say why in the body:

```text
revert: require an API key on the search endpoint

This reverts commit 1a2b3c4. Partner integrations had not
been given keys yet.
```
