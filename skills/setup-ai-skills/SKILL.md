---
name: setup-ai-skills
description: "Sets up or updates the agent skills of a repository: inspects the codebase for its languages, frameworks, libraries and tools, recommends the official first-party skills published by those technologies' own maintainers, plus a few curated community skills that fit the kind of repository, and installs only what the user confirms. Use whenever the user asks to set up, add, install, recommend, audit or update AI skills, agent skills or coding-agent best practices for a project, asks which skills a repo should have, or is preparing a new or existing repository for work with AI agents, even if they name no technology."
---

# Set up AI skills

Give a repository the skills that help agents follow its technologies' best practices. Recommend little, recommend only what is trustworthy, and install nothing without a clear yes.

A skill runs with the agent's permissions and shapes every later session, so each one is a dependency to choose with care. That is why this skill is conservative: official sources first, clear evidence only, and the user decides.

## Workflow

- [ ] 1. **Inspect the repository.** Read manifests, lock files and configuration: `package.json`, `*.csproj` and solution files, `pyproject.toml`, `composer.json`, `pubspec.yaml`, `go.mod`, `Cargo.toml`, `Dockerfile`, infrastructure files, and workspace files such as `nx.json`. In a monorepo, look at each project. Read only: run no install, build or script.
- [ ] 2. **Decide what kind of repository it is:** software, infrastructure, documentation, data or a mix. The community list depends on this.
- [ ] 3. **Find what is already set up:** skill folders such as `.agents/skills` and `.claude/skills`, a `skills-lock.json`, plugins enabled in the agent's project settings, and vendor blocks in `AGENTS.md`. Those are candidates for an update, not a second install.
- [ ] 4. **Match the evidence against the catalogue** below and in [references/catalogue.md](references/catalogue.md). Then match the kind of repository against [references/community.md](references/community.md).
- [ ] 5. **Present the recommendations and ask.** Use the format under "What to present". Then stop and wait for the answer.
- [ ] 6. **Install what was confirmed, and only that.** Open the source's own page first and use the command it documents today, for the agent in use. Install into the project, not the user's home folder.
- [ ] 7. **Check and report:** what was installed and where, what was skipped and why, which files changed, and anything the user must do by hand.

## Rules for recommending

- **Official means first-party.** The publisher is the technology's own maintainers or vendor: their organisation on the code host, or their own documentation. A name that sounds official isn't proof. Check who owns the source.
- **Clear evidence only.** A direct dependency or the technology's own configuration file counts. A transitive dependency, a mention in a readme or a leftover file doesn't.
- **Core first.** Recommend the main skill for each main technology. Offer extras as optional, and say what they add. A repository rarely needs more than a handful.
- **Say when there is nothing.** Many popular technologies publish no official skills. Report that plainly. Don't fill the gap with a community skill that isn't on the curated list.
- **Unknown technology.** If the repository's main technology isn't in the catalogue, look on its maintainers' own site or organisation for official skills. Recommend one only if the publisher is clearly first-party.
- **Skip what overlaps.** When two skills cover the same ground, prefer the official one, and don't offer both.

## Rules for installing

- **Ask first, every time.** This covers installing, updating and removing. A general "set it up" is a request for recommendations, not a yes to each one.
- **Confirm the command at its source.** Commands and names change. The catalogue says where to look, and the source wins when they differ.
- **Use the method that fits the agent in use.** Prefer, in order: the vendor's own tool, such as `aspire agent init`; the agent's plugin system, when the vendor publishes a plugin for it; then the cross-agent `npx skills add`, which writes to `.agents/skills`.
- **Project scope.** Skills belong to the repository, so the whole team gets them. Use a user-wide install only when asked.
- **No usage data by default.** Set `DISABLE_TELEMETRY=1` when running `npx skills`, unless the user wants otherwise.
- **Leave versions to the installer.** Don't pin or match versions here, unless the source says a version is required.
- **Never overwrite.** Don't replace or delete an existing skill, lock file or instruction file without asking. Commit the lock file and the installed skills only if the user asks for a commit.
- **Missing prerequisite.** If a command needs a tool that isn't installed, say so and give the command. Don't install the tool.

## What to present

Group the list so that it is always clear who stands behind each skill:

```text
Detected: Angular 21 (angular.json, @angular/core), Nx (nx.json), Docker (Dockerfile)

Official
1. Angular, by the Angular team. Matches: angular.json. Source: https://angular.dev/ai/agent-skills
   Install: npx skills add https://github.com/angular/skills
2. Nx, by the Nx team. Matches: nx.json. Source: https://github.com/nrwl/nx-ai-agents-config
   Install: nx configure-ai-agents

Optional
3. Docker, by Docker. Matches: Dockerfile. Adds: Compose and build patterns.

Community, curated
4. superpowers, by Jesse Vincent. For: software repositories. Note: adds a session-start step.

Already installed: none
No official skills exist for: Tailwind CSS

Which of these should I install? (numbers, "all official", or "none")
```

## Catalogue

Official first-party skills for the most used technologies, checked on 2026-12-14. More are in [references/catalogue.md](references/catalogue.md).

| Technology | Evidence in the repo | Publisher and source | Usual install |
| :--- | :--- | :--- | :--- |
| Angular | `angular.json`, `@angular/core` | Angular team, <https://angular.dev/ai/agent-skills> | `npx skills add https://github.com/angular/skills` |
| .NET, C#, ASP.NET Core | `*.csproj`, `*.sln`, `*.slnx`, `global.json` | .NET team, <https://github.com/dotnet/skills> | Plugin marketplace `dotnet/skills`, then the plugins that fit |
| Aspire | `*.AppHost.csproj`, `Aspire.Hosting*` packages, `apphost.cs` | Microsoft, <https://aspire.dev/get-started/aspire-skills/> | `aspire agent init` |
| Azure | `azure.yaml`, `*.bicep`, `Azure.*` or `@azure/*` packages | Microsoft, <https://github.com/microsoft/azure-skills> | Plugin marketplace `microsoft/azure-skills` |
| TypeScript | `tsconfig.json`, `typescript` | Microsoft, <https://github.com/microsoft/typescript-skills> | Plugin marketplace `microsoft/typescript-skills` |
| Next.js | `next`, `next.config.*` | Vercel, <https://nextjs.org/docs/app/guides/ai-agents> | `npx skills add vercel/next.js` |
| Svelte, SvelteKit | `svelte.config.js`, `svelte`, `@sveltejs/kit` | Svelte team, <https://svelte.dev/docs/ai/skills> | `npx skills add sveltejs/ai-tools` |
| Nx | `nx.json` | Nx team, <https://github.com/nrwl/nx-ai-agents-config> | `nx configure-ai-agents` |
| Expo, React Native | `expo`, `app.json`, `eas.json` | Expo, <https://docs.expo.dev/skills> | `npx skills add expo/skills` |
| Flutter, Dart | `pubspec.yaml` | Flutter and Dart teams, <https://docs.flutter.dev/ai/get-started> | `npx skills add flutter/agent-plugins`, `npx skills add dart-lang/skills` |
| Supabase | `supabase/config.toml`, `@supabase/supabase-js` | Supabase, <https://github.com/supabase/agent-skills> | `npx skills add supabase/agent-skills` |
| Firebase | `firebase.json`, `.firebaserc` | Firebase, <https://github.com/firebase/agent-skills> | `npx skills add firebase/skills` |
| Cloudflare | `wrangler.toml`, `wrangler.jsonc` | Cloudflare, <https://github.com/cloudflare/skills> | `npx skills add https://github.com/cloudflare/skills` |
| Stripe | `stripe`, `@stripe/stripe-js` | Stripe, <https://github.com/stripe/ai> | The Stripe plugin for the agent in use |
| Playwright | `playwright.config.*`, `@playwright/test` | Microsoft, <https://github.com/microsoft/playwright-cli> | `playwright-cli install --skills` |
| Terraform, Packer | `*.tf`, `.terraform.lock.hcl`, `*.pkr.hcl` | HashiCorp, <https://github.com/hashicorp/agent-skills> | `npx skills add hashicorp/agent-skills` |
| Docker | `Dockerfile`, `compose.yaml` | Docker, <https://github.com/docker/skills> | `npx skills add docker/skills` |
| AWS | `cdk.json`, SAM `template.yaml`, `amplify/` | AWS, <https://github.com/awslabs/agent-plugins> | Plugin marketplace `awslabs/agent-plugins` |
| Google Cloud | `app.yaml`, `cloudbuild.yaml`, `@google-cloud/*` | Google, <https://github.com/google/skills> | `npx skills add google/skills` |
| Prisma | `prisma/schema.prisma`, `@prisma/client` | Prisma, <https://github.com/prisma/skills> | `npx skills add prisma/skills` |
| FastAPI | `fastapi` in Python dependencies | FastAPI, <https://fastapi.tiangolo.com/ai-development/> | `uvx library-skills` |
| Laravel | `artisan`, `laravel/framework` | Laravel, <https://laravel.com/docs/boost> | `composer require laravel/boost --dev`, then `php artisan boost:install` |
| uv, Ruff, ty | `uv.lock`, `[tool.uv]`, `[tool.ruff]`, `ruff.toml` | Astral, <https://github.com/astral-sh/agent-plugins> | Plugin marketplace `astral-sh/agent-plugins` |

"Plugin marketplace" means the agent's own plugin commands. [references/catalogue.md](references/catalogue.md) gives them per agent, with the skills each source holds and which to treat as core.

**No official skills** exist, as of that date, for React (from its own team), Vue, Nuxt, Astro, Tailwind CSS, Node.js, Django, Rails, Spring, Go, Rust, Kubernetes or PostgreSQL itself. Report that. Don't substitute.

## Gotchas

- **Official-looking isn't official.** `github/awesome-copilot` calls itself community-created. `vuejs-ai/skills` isn't the Vue team. Registry listings named after a framework are mostly third-party. The list of look-alikes is in [references/catalogue.md](references/catalogue.md).
- **Vercel's React skills are Vercel's.** `vercel-labs/agent-skills` is first-party for Vercel, not for React. Offer it as optional in a React project, labelled as Vercel's guidance.
- **Some sources are large.** Azure, Google Cloud and .NET hold many skills or plugins. Recommend the few that match the evidence, never the whole set.
- **Some installers change more than skills.** A vendor tool may also add an MCP server, hooks or a block in `AGENTS.md`. Say so before installing, and decline the extras unless the user wants them.
- **Some skills ship with the package.** Next.js and FastAPI keep version-matched guidance inside the installed package. Follow the vendor's page instead of copying files.
- **Moved and archived sources.** Repositories get renamed or superseded. If a source says it has moved, follow it to the new place and confirm that the publisher is the same.
- **A non-interactive run can't ask.** If nobody can answer, present the recommendations and stop there. Don't treat silence as a yes.

## More detail

- Read [references/catalogue.md](references/catalogue.md) for the commands per agent, the skills inside each source, more technologies and the look-alikes to avoid.
- Read [references/community.md](references/community.md) for the curated community skills and how to add one.
