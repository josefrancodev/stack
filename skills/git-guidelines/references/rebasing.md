# Rebasing in detail

## Tidying a branch without an editor

Mark corrections as you go, naming the commit each one belongs to:

```bash
git commit --fixup <sha>
```

Then fold them in. `GIT_SEQUENCE_EDITOR=true` accepts the proposed order without opening an editor:

```bash
GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash origin/main
```

To squash a whole branch into one commit:

```bash
git reset --soft "$(git merge-base origin/main HEAD)"
git commit -m "feat(search): add filters by date"
```

To reword, reorder or drop commits, rebuild the branch instead of scripting the editor. Note the current tip with `git rev-parse HEAD`, run `git reset --soft "$(git merge-base origin/main HEAD)"`, unstage with `git reset`, and commit the changes again in the order and with the messages you want. Compare the result with the old tip using `git diff <old-tip> HEAD`. It must be empty.

## Resolving conflicts

A rebase replays commits one at a time, so the same conflict can come up more than once.

1. `git status` lists the files in conflict.
2. During a rebase, "ours" is the branch being rebased onto, and "theirs" is the commit being replayed. That is the reverse of a merge.
3. Edit each file to the correct result, remove the markers and `git add` it.
4. Run `git rebase --continue`. If the commit became empty because the target already has the change, run `git rebase --skip`.
5. When it finishes, run the tests.

If the conflicts are larger than expected, stop with `git rebase --abort` and tell the user, instead of guessing.

## Recovering

Nothing is lost for a few weeks after a rebase. `git reflog` lists where the branch pointed before:

```bash
git reflog
git reset --hard <entry before the rebase>
```

`ORIG_HEAD` also points to the tip from before the last rebase. `git reset --hard` discards uncommitted work, so check `git status` first.

## Pushing a rebased branch

```bash
git push --force-with-lease
```

This refuses to push if the remote branch has commits you haven't seen, which a plain `--force` would delete. If it refuses, fetch, look at what arrived, and rebase onto it.

## When not to rebase

- The branch is `main` or another branch that people pull from.
- Other people have work based on the branch, and haven't agreed to it.
- The project keeps merge commits on purpose, for example to mark releases.
