---
name: setup-file-structure
description: Scaffolds a repository's folders and root files with bundled scripts, as a monorepo (services, apps, libs, docs, ci, infra) or a single project. Use when starting a repository, setting up or standardising its structure, or adding a service, app or library folder.
---

# Set up the file structure

Create a repository's folders and root files by running the bundled script, so the result is the same every time and in every technology.

The script decides what the files contain. Your part is to find out what the user wants, show them what will be created, and run it after they agree. Don't write the files by hand: hand-written files differ from run to run, and that is what this skill exists to prevent.

## Workflow

- [ ] 1. **Look at the target folder.** Note whether it is empty or already holds files, and whether it is a Git repository.
- [ ] 2. **Decide the kind.** `monorepo` holds several projects: services, apps and their shared libraries. `single` holds one project. Take it from the request or from what is already there. If neither settles it, ask.
- [ ] 3. **Collect the answers** listed under "What to ask". Ask for everything that is missing in one message. Don't guess a name or a description.
- [ ] 4. **Run the script with `--dry-run`** and show the user the full list it prints: what it will create, what it will skip and any conflict.
- [ ] 5. **Wait for a yes.** Do this every time, even when the request was detailed. If they want changes, change the flags and show a new dry run.
- [ ] 6. **Run the same command without `--dry-run`.**
- [ ] 7. **Run `check`** with the same `--kind`. Continue only when it reports that the structure is complete.
- [ ] 8. **Report** what was created, what was skipped because it existed, and what is left for the user to fill in.

## Never remove what is there

In a repository that already has content, only add. Don't delete, move, rename or rewrite an existing file or folder to make it fit the layout, even if it looks wrong or unused. The user's work may depend on it in ways the files don't show.

The script follows the same rule: it skips a file that exists, and when a planned path is blocked it reports a conflict and writes nothing. When that happens, tell the user what conflicts and ask what to do. A skipped `README.md` or `.gitignore` stays as the user wrote it. You may offer to add what the template would have brought, and do it only if they agree.

## What to ask

| Answer | Flag | Notes |
| :--- | :--- | :--- |
| Kind | `--kind monorepo` or `--kind single` | |
| Name | `--name` | As the README should title it. |
| Description | `--description` | One sentence. |
| First projects, monorepo only | `--service`, `--app`, `--service-lib`, `--app-lib` | Optional and repeatable. Lowercase letters, digits and hyphens. |
| Infrastructure, single only | `--infra` | A monorepo always has `infra/`. |
| Optional root files | `--with security,code-of-conduct,codeowners,changelog` | Offer `security` and `code-of-conduct` for a public repository. |
| Contact for reports | `--contact` | Needed by `security` and `code-of-conduct`. |
| Default reviewer | `--codeowner` | Needed by `codeowners`: a handle such as `@org/team`. |

## Run the script

The script is [scripts/scaffold.py](scripts/scaffold.py). It needs Python 3.8 or later and nothing else. Use `python3`, or `python` or `py -3` on Windows. If there is no Python, stop and tell the user. Don't recreate the files by hand.

```text
python3 <skill-folder>/scripts/scaffold.py init --target <repository> \
  --kind monorepo --name "Shop" --description "An online shop." \
  --service order-api --app web --app-lib ui-kit --dry-run
```

`init` creates everything for a kind. The other commands each create one part, for a repository that already has the rest:

| Command | Creates |
| :--- | :--- |
| `init` | The root files and every area of the kind. |
| `root` | The root files only. Takes the same flags as `init`, without the projects. |
| `docs` | `docs/`, `docs/adrs/` with the MADR template, and `docs/arc42/` with its twelve sections. |
| `ci`, `infra` | That folder, with a README on what belongs there. |
| `service <name>`, `app <name>` | `services/<name>/` or `apps/<name>/`, with a README. |
| `lib --for services <name>`, `lib --for apps <name>` | `libs/services/<name>/` or `libs/apps/<name>/`, with a README. |
| `check --kind <kind>` | Nothing. It lists what is missing. |

Every command takes `--target` and, except `check`, `--dry-run`. An error names the flag to fix. Run a command with `--help` for its flags.

## What it creates

Root files, always: `README.md`, `CONTRIBUTING.md`, `.gitignore`, `.gitattributes` and `.editorconfig`.

A monorepo:

```text
services/<service-name>/     one folder per backend service
libs/services/<lib-name>/    libraries shared by services
apps/<app-name>/             one folder per client application
libs/apps/<lib-name>/        libraries shared by apps
docs/adrs/                   architecture decision records
docs/arc42/                  the architecture, in the arc42 sections
ci/                          pipeline scripts and shared steps
infra/                       infrastructure as code
```

A single project gets the root files, `docs/` and `ci/`, and `infra/` when asked. Its code layout is left to the project's own tooling.

## Gotchas

- **The structure is technology agnostic, and stays so.** A new service or app is a folder and a README. Don't add manifests, source folders or build files as part of this skill. The project's own tooling creates those afterwards.
- **`.gitignore` is a base.** It covers secrets, logs, OS and editor files. Tell the user to add their language's entries, or add them when the technology is chosen.
- **`ci/` isn't where hosts look.** Most hosts read pipelines from their own folder, such as `.github/workflows/`. Those files should call the scripts in `ci/`. Say this when the user asks where pipelines go.
- **No licence and no agent files.** `LICENSE` and instruction files for AI agents, such as `AGENTS.md`, are set up separately. Don't create them as part of this skill. Tell the user in the report that they are still to do.
- **The script never runs Git.** If the target isn't a repository, offer to run `git init`. Don't commit unless asked.
- **The target must exist.** Create the folder for a new repository before the first run.
- **Run from anywhere.** The script finds its templates next to itself, so only `--target` depends on where you are.

## Example

Input:

```text
set up this empty folder as a monorepo for our shop. two services, orders and payments, and a web app
```

Output: one message that asks for the description and whether the repository is public. After the answers, a dry run of:

```text
python3 <skill-folder>/scripts/scaffold.py init --target . --kind monorepo --name "Shop" \
  --description "The shop's services and web app." \
  --service orders --service payments --app web --dry-run
```

Then the list is shown, the user says yes, the command runs without `--dry-run`, and `check --kind monorepo` passes.

The ADR template is the one from the MADR project, and the architecture sections follow arc42.
