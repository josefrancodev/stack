# Community files

Read this during the audit, and when writing one of these files. Templates are in [assets/](../assets/). Fill each placeholder from the repository or from the user's answers, and remove a section that has nothing to say.

## The files

Each entry says where the file goes, what it must hold, and what makes an existing one thin.

- **`README.md`,** in the root. See [readme.md](readme.md).
- **`LICENSE`,** in the root. See [licences.md](licences.md). Thin: a text that was edited, a missing copyright line where the licence has one, or a licence that differs from what the manifest or README says.
- **`CONTRIBUTING.md`,** in the root. Template: `CONTRIBUTING.md.tmpl`. It must hold how to set the project up, the exact commands for the checks, and how to propose a change. Thin: it only says "pull requests welcome", or its commands don't exist.
- **`CODE_OF_CONDUCT.md`,** in the root. Template: `CODE_OF_CONDUCT.md.tmpl`. It must name a private contact that someone reads. Ask the user for it. Thin: a placeholder contact, such as `[INSERT EMAIL]`.
- **`SECURITY.md`,** in the root. Template: `SECURITY.md.tmpl`. It must say how to report a vulnerability privately. Promise a response time only if the user gives one. Thin: it sends reports to the public issue tracker.
- **Issue templates,** in `.github/ISSUE_TEMPLATE/` on GitHub. Templates: `github/ISSUE_TEMPLATE/`. Adapt the environment questions to the project.
- **A pull request template,** as `.github/PULL_REQUEST_TEMPLATE.md` on GitHub. Template: `github/PULL_REQUEST_TEMPLATE.md.tmpl`.

Offer these only when they fit:

- **`CHANGELOG.md`,** when the project has releases. Don't write past entries from the commit history without asking.
- **`SUPPORT.md`,** when questions should go somewhere other than the issue tracker.
- **`CODEOWNERS`,** when there are several maintainers with their own areas.

A small project doesn't need every file. For a personal project with one maintainer, the README, the licence and a short contributing guide are enough. Say which files you would skip and why.

## Other hosts

The root files work everywhere. Issue and pull request templates have another place on each host, such as `.gitlab/issue_templates/` and `.gitlab/merge_request_templates/` on GitLab. Use the host's own location, and skip the templates if you aren't sure of it.

## Settings that files can't fix

Report these as advice. Don't change them:

- A one-line description and a link to the documentation or home page.
- Topics, so the project can be found.
- A social preview image.
- Private vulnerability reporting, if `SECURITY.md` points to it.
- Branch protection on the default branch.

## Before going public

Check for these, report what you find, and change nothing. Read the files only: don't print a secret's value in the report, give its file and line.

- **Secrets:** keys, tokens, passwords and private certificates, in the files and in sample configuration.
- **Private details:** internal hostnames, private URLs, email addresses, names of customers or colleagues, and ticket numbers from a private tracker.
- **Files that shouldn't be published:** environment files, database dumps, editor and system folders, large binaries.
- **Notes to self:** unfinished drafts, debug notes and remarks about people.

A secret that was ever committed is still in the history after the file is fixed. Tell the user that it must be revoked and replaced, and that cleaning the history is a separate step they should decide on. Don't rewrite history.
