# Catalogue of official skills

Checked on 2026-12-14 against each publisher's own documentation or organisation. Sources change, so open the source before installing, and trust it over this file.

## How the install methods work

**The cross-agent installer.** `npx skills add <source>` installs into the current project, under `.agents/skills`, and records it in `skills-lock.json`.

- `--list` shows the skills in a source without installing.
- `--skill <name>` picks one. `--agent <agent>` targets one agent. `--global` installs for the user instead of the project.
- `npx skills update` updates, and `npx skills install` restores from the lock file.
- It sends anonymous usage data unless `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` is set. It needs Node.js 22.20 or later.

```bash
DISABLE_TELEMETRY=1 npx skills add angular/skills --list
```

**A plugin marketplace.** Some vendors publish a plugin, which may bundle skills with other parts. The commands depend on the agent:

- Claude Code: `/plugin marketplace add <owner>/<repo>`, then `/plugin install <plugin>@<marketplace>`
- Codex: `codex plugin marketplace add <owner>/<repo>`, then `codex plugin add <plugin>@<marketplace>`
- Gemini CLI: `gemini extensions install https://github.com/<owner>/<repo>`

For a project-wide plugin, record it in the agent's project settings so that the team gets it too.

**A vendor tool.** A few technologies install their skills with their own command. Prefer it: it picks what fits the project.

## Core technologies

| Technology | Source | Plugin or marketplace | Core skills | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Angular | `angular/skills` | | `angular-developer`, `angular-new-app` | `angular-new-app` is for new projects only |
| .NET | `dotnet/skills` | `<plugin>@dotnet-agent-skills` | `dotnet`, plus the one for the workload | No `npx skills` route is documented |
| Aspire | `microsoft/aspire-skills` | `aspire@aspire-skills` | `aspire` | `aspire agent init --scope project`. MCP is opt-in. |
| Azure | `microsoft/azure-skills` | `azure@azure-skills` | `azure-prepare`, `azure-validate`, `azure-deploy` | Bundles the Azure MCP server |
| TypeScript | `microsoft/typescript-skills` | `typescript@typescript-skills` | `typescript-strict`, `typescript-project-setup` | New and small. Optional. |
| Next.js | `vercel/next.js` | | `next-dev-loop` | Workflow skills only. Framework knowledge ships in the package. |
| Svelte | `sveltejs/ai-tools` | Svelte's own plugins | `svelte-code-writer`, `svelte-core-bestpractices` | |
| Nx | `nrwl/nx-ai-agents-config` | `nx@nx-plugins` | Chosen by `nx configure-ai-agents` | Also edits agent instruction files |
| Expo | `expo/skills` | `expo@claude-plugins-official` | `expo-overview`, `expo-router`, `expo-upgrade` | EAS skills only when `eas.json` exists |
| Flutter | `flutter/agent-plugins` | `dart-flutter@dart-flutter` | `flutter-apply-architecture-best-practices` | Many small task skills: pick a few |
| Dart | `dart-lang/skills` | Same plugin as Flutter | `dart-run-static-analysis`, `dart-add-unit-test` | |
| Supabase | `supabase/agent-skills` | `supabase@supabase-agent-skills` | `supabase`, `supabase-postgres-best-practices` | |
| Firebase | `firebase/skills` | `firebase@firebase` | `firebase-basics`, plus one per product in use | |
| Cloudflare | `cloudflare/skills` | `cloudflare@cloudflare` | `cloudflare`, `wrangler`, `workers-best-practices` | |
| Stripe | `stripe/ai` | `stripe@claude-plugins-official`, `stripe@openai-curated` | | Plugin first. Check the source for skill names. |
| Playwright | `microsoft/playwright-cli` | | The CLI's own skill | For driving a browser, not for writing tests. `--skills=agents` writes to `.agents/skills`. |
| Terraform | `hashicorp/agent-skills` | `terraform@hashicorp`, `packer@hashicorp` | `terraform-style-guide` | |
| Docker | `docker/skills` | `docker-skills@docker` | `docker-project-foundations`, `docker-compose-patterns`, `docker-build-strategies` | |
| AWS | `awslabs/agent-plugins` | `<plugin>@agent-plugins-for-aws` | `deploy-on-aws`, `aws-serverless` | Plugins that bundle skills and MCP |
| Google Cloud | `google/skills` | `<plugin>@google-plugins` | The product skills in use | Gemini API skills are separate, in `google-gemini/gemini-skills` |
| Prisma | `prisma/skills` | | `prisma-cli`, `prisma-client-api` | |
| FastAPI | Inside the `fastapi` package | | `fastapi` | `uvx library-skills install --skill fastapi` |
| Laravel | `laravel/boost` | | Chosen from `composer.json` | Update with `php artisan boost:update` |
| uv, Ruff, ty | `astral-sh/agent-plugins` | `astral@astral-sh` | `uv`, `ruff`, `ty` | No `npx skills` route is documented |

For .NET, choose plugins by workload: `dotnet-aspnetcore` for web projects, `dotnet-blazor`, `dotnet-maui`, `dotnet-data` for Entity Framework, `dotnet-test` when there are test projects, and `dotnet-upgrade` only when an upgrade is planned.

## More technologies

| Technology | Evidence in the repo | Source | Install |
| :--- | :--- | :--- | :--- |
| Vercel, and React as Vercel sees it | `vercel.json`, `react` | `vercel-labs/agent-skills` | `npx skills add vercel-labs/agent-skills` |
| Clerk | `@clerk/*` | `clerk/skills` | `npx skills add clerk/skills` |
| Better Auth | `better-auth` | <https://better-auth.com/docs/ai-resources/skills> | `npx skills add better-auth/skills` |
| Convex | `convex/` folder, `convex` | `get-convex/agent-skills` | `npx skills add convex/agent-skills` |
| Neon | `@neondatabase/serverless` | `neondatabase/agent-skills` | `npx skills add neondatabase/agent-skills` |
| MongoDB | `mongodb`, `mongoose`, `pymongo` | `mongodb/agent-skills` | `npx skills add mongodb/agent-skills` |
| Redis | `redis`, `ioredis` | `redis/agent-skills` | `npx skills add redis/agent-skills` |
| Sentry | `@sentry/*`, `sentry-sdk` | `getsentry/sentry-for-ai` | The Sentry plugin for the agent in use |
| Hugging Face | `transformers`, `datasets`, `huggingface_hub` | `huggingface/skills` | Plugin marketplace `huggingface/skills` |
| Remotion | `remotion`, `@remotion/*` | `remotion-dev/skills` | `npx remotion skills add` |
| Shopify | `shopify.app.toml`, `@shopify/*`, `*.liquid` | `Shopify/shopify-ai-toolkit` | The Shopify plugin for the agent in use |
| Azure SDKs | `Azure.*`, `@azure/*`, `azure-*` packages | `microsoft/skills` | `npx skills add microsoft/skills --list`, then pick. Marked as work in progress. |
| Figma | Code Connect files, Figma links in the docs | `figma/mcp-server-guide` | The Figma plugin. Skills come with its MCP server. |

Treat everything in this table as optional, apart from the technology the repository is built around.

## No official skills

As of the check date, these have no skills from their own maintainers:

- **React.** Vercel's `react-best-practices` is the nearest vendor option, and is optional.
- **Vue and Nuxt.** Nuxt documents an `llms.txt` only. Nuxt UI has a skill in its own repository.
- **Astro.** It offers a documentation MCP server, not skills.
- **Tailwind CSS, Drizzle, Node.js.**
- **Django, Rails, Spring, Go, Rust.**
- **Kubernetes and PostgreSQL.** Cloud and database vendors cover their own products only.

When a repository is built on one of these, say that no official skill exists. Mention the vendor's other aid, such as an MCP server, if it has one, and leave it to the user.

## Look-alikes to avoid

These are often taken for official, and aren't:

- `github/awesome-copilot`: in GitHub's organisation, but "community-created" by its own description.
- `vuejs-ai/skills`: not the Vue organisation, and self-described as a community experiment.
- `antfu/skills` and `onmax/nuxt-skills`: personal collections. The second is discontinued.
- `callstackincubator/agent-skills`: a React Native consultancy, not Meta or Expo.
- `getsentry/skills`: Sentry's internal engineering practices, not guidance for Sentry users.
- `vercel-labs/next-skills`, `getsentry/sentry-agent-skills` and `openai/skills`: superseded, archived or deprecated.
- "Awesome" lists and registry entries named after a framework: mostly third-party. Check the owner.

## Checking a source that isn't listed

1. Start from the technology's own documentation site, and look for a page on AI, agents or skills.
2. Confirm that the repository belongs to the organisation that publishes the technology itself.
3. Read its readme for the words "official", "community" or "experiment", and for a notice that it has moved.
4. Use the install command that page gives. If none of this can be confirmed, don't recommend it.
