// Checks every skill against the Agent Skills specification, its test prompts and its place in its topic's index,
// every agent against the fields that tools share, the relative links in all Markdown files,
// and that the Claude Code manifests have no version.
// Usage: pnpm run validate
// Specification: https://agentskills.io/specification
// Best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, join, relative, resolve, sep } from "node:path";

const root = resolve(import.meta.dirname, "..");
const skillsFolder = join(root, "skills");
const skillTemplate = join(root, "templates", "skill", "SKILL.md");
const agentsFolder = join(root, "agents");

const SKILL_FIELDS = ["name", "description", "license", "compatibility", "metadata", "allowed-tools"];
/**
 * Fields outside the specification that one tool reads and the others ignore, so they are safe to keep.
 * `disable-model-invocation` stops Claude Code from using a skill unless the user asks for it by name.
 * `user-invocable: false` hides a skill from Claude Code's command menu, while the agent can still load it.
 */
const SKILL_TOOL_FIELDS = ["disable-model-invocation", "user-invocable"];
const AGENT_FIELDS = ["name", "description", "mode"];
const MAX_LINES = 500;
/** With fewer test prompts, a comparison with and without the skill says little. */
const MIN_EVALS = 3;
/** skill-creator keeps its test runs in skills/<name>-workspace/, which Git ignores. */
const WORKSPACE = /-workspace$/;
/** Claude Code keeps a subagent's copy of the repository here, which Git ignores. */
const WORKTREES = join(root, ".claude", "worktrees");

/** Syntax that only Claude Code expands. Other agents would read it as plain text. */
const CLAUDE_ONLY: [RegExp, string][] = [
  [/\$ARGUMENTS\b/, "$ARGUMENTS"],
  [/\$\{CLAUDE_\w+\}/, "${CLAUDE_...}"],
  [/(^|\s)!`[^`]+`/m, "!`command`"],
];

const errors: string[] = [];

function report(file: string, message: string): void {
  errors.push(`${relative(root, file)}: ${message}`);
}

/**
 * Reads the top-level fields of the frontmatter. It covers the YAML that we need: plain and quoted text,
 * block text (`>` and `|`) and the nested `metadata` map, whose content it doesn't check.
 */
function parseFrontmatter(file: string, text: string): Map<string, string> | undefined {
  const block = /^---\n([\s\S]*?)\n---(?:\n|$)/.exec(text)?.[1];
  if (block === undefined) {
    report(file, "must start with frontmatter between two --- lines");
    return undefined;
  }

  const fields = new Map<string, string>();
  let current: string | undefined;
  for (const line of block.split("\n")) {
    if (line.trim() === "" || line.startsWith("#")) continue;
    if (/^\s/.test(line) && current !== undefined) {
      fields.set(current, `${fields.get(current)} ${line.trim()}`.trim());
      continue;
    }
    const match = /^([\w-]+):(?:\s+(.*))?$/.exec(line);
    if (!match) {
      report(file, `can't read this frontmatter line: ${line}`);
      current = undefined;
      continue;
    }
    current = match[1]!;
    if (fields.has(current)) report(file, `"${current}" appears twice`);

    const raw = (match[2] ?? "").trim();
    const quoted = /^(["'])(.*)\1$/.exec(raw);
    if (!quoted && /:\s|\s#/.test(raw)) {
      report(file, `"${current}" must be in quotes, because it contains ": " or " #"`);
    }
    fields.set(current, quoted ? quoted[2]! : /^[>|][+-]?$/.test(raw) ? "" : raw);
  }
  return fields;
}

function checkPortable(file: string, text: string): void {
  for (const [pattern, label] of CLAUDE_ONLY) {
    if (pattern.test(text)) report(file, `uses ${label}, which only works in Claude Code`);
  }
}

/** Checks the two fields that skills and agents share. */
function checkIdentity(file: string, fields: Map<string, string>, expectedName: string): void {
  const name = fields.get("name") ?? "";
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name) || name.length > 64) {
    report(file, "name must be 1 to 64 lowercase letters, digits and single hyphens");
  }
  if (name !== expectedName) report(file, `name is "${name}" but its path says "${expectedName}"`);

  const description = fields.get("description") ?? "";
  if (description.length < 1 || description.length > 1024) {
    report(file, `description must be 1 to 1024 characters, not ${description.length}`);
  }
}

function checkSkill(file: string, expectedName: string): void {
  if (!existsSync(file)) {
    report(dirname(file), "has no SKILL.md");
    return;
  }

  const text = readFileSync(file, "utf8").replaceAll("\r\n", "\n");
  const lines = text.trimEnd().split("\n").length;
  if (lines > MAX_LINES) report(file, `has ${lines} lines; move detail to references/ to stay within ${MAX_LINES}`);
  checkPortable(file, text);

  const fields = parseFrontmatter(file, text);
  if (!fields) return;

  for (const field of fields.keys()) {
    if (!SKILL_FIELDS.includes(field) && !SKILL_TOOL_FIELDS.includes(field)) {
      report(file, `"${field}" is not in the Agent Skills specification`);
    }
  }

  checkIdentity(file, fields, expectedName);
  if (/claude|anthropic/.test(fields.get("name") ?? "")) report(file, 'name must not contain "claude" or "anthropic"');
  if (/<[^>]+>/.test(fields.get("description") ?? "")) report(file, "description must not contain XML tags");

  const compatibility = fields.get("compatibility");
  if (compatibility !== undefined && (compatibility.length < 1 || compatibility.length > 500)) {
    report(file, `compatibility must be 1 to 500 characters, not ${compatibility.length}`);
  }
}

function checkAgent(name: string): void {
  const file = join(agentsFolder, name);
  if (!name.endsWith(".md")) {
    report(file, "agents/ holds one Markdown file per agent, and nothing else");
    return;
  }

  const text = readFileSync(file, "utf8").replaceAll("\r\n", "\n");
  checkPortable(file, text);

  const fields = parseFrontmatter(file, text);
  if (!fields) return;

  for (const field of fields.keys()) {
    if (!AGENT_FIELDS.includes(field)) report(file, `"${field}" doesn't work the same way in every tool`);
  }
  checkIdentity(file, fields, name.slice(0, -".md".length));
  if (fields.get("mode") !== "subagent") report(file, 'mode must be "subagent", or OpenCode treats it as a main agent');
  if (text.replace(/^---\n[\s\S]*?\n---(?:\n|$)/, "").trim() === "") report(file, "has no prompt after the frontmatter");
}

/** Every skill keeps its test prompts in evals/evals.json, so a file anywhere else is easy to miss. */
function checkEvals(name: string): void {
  const folder = join(skillsFolder, name);
  const misplaced = join(folder, "evals.json");
  if (existsSync(misplaced)) report(misplaced, "belongs in evals/evals.json, like every other skill");

  const file = join(folder, "evals", "evals.json");
  if (!existsSync(file)) return;
  let count = 0;
  try {
    const evals = JSON.parse(readFileSync(file, "utf8")).evals;
    count = Array.isArray(evals) ? evals.length : 0;
  } catch {
    report(file, "is not valid JSON");
    return;
  }
  if (count < MIN_EVALS) report(file, `needs at least ${MIN_EVALS} test prompts in "evals", not ${count}`);
}

/** A topic's index is how a flow finds the topic's skills, so a skill that it doesn't list is never loaded. */
function checkIndexed(name: string, all: string[]): void {
  const topic = all.find((other) => name.startsWith(`${other}-`));
  if (topic === undefined) return;
  const index = join(skillsFolder, topic, "SKILL.md");
  if (existsSync(index) && !readFileSync(index, "utf8").includes(`\`${name}\``)) {
    report(index, `doesn't list \`${name}\`, so add it to the index and say when to load it`);
  }
}

/** The skill folder that a file belongs to, if any. */
function skillOf(file: string): string | undefined {
  const [top, skill, ...rest] = relative(root, file).split(sep);
  return top === "skills" && rest.length > 0 ? join(skillsFolder, skill!) : undefined;
}

function checkLinks(file: string): void {
  const prose = readFileSync(file, "utf8")
    .replace(/^(`{3,}|~{3,})[\s\S]*?^\1/gm, "")
    .replace(/`[^`\n]*`(?!\])/g, "");
  const skill = skillOf(file);
  const isAgent = dirname(file) === agentsFolder;

  for (const [, link] of prose.matchAll(/\]\(<?([^)\s>]+)/g)) {
    if (/^([a-z][a-z\d+.-]*:|#|\/\/)/i.test(link!)) continue;
    const target = resolve(dirname(file), decodeURI(link!.split("#")[0]!));
    if (!existsSync(target)) report(file, `broken link: ${link}`);
    else if (isAgent) report(file, `links to a file, which breaks when the agent is installed: ${link}`);
    else if (skill && !(target + sep).startsWith(skill + sep)) {
      report(file, `links outside its skill folder, which breaks when it is installed: ${link}`);
    }
  }
}

/** With a version, Claude Code only updates the plugin when that number changes. Without one, every commit counts. */
function checkNoVersion(name: string): void {
  const file = join(root, ".claude-plugin", name);
  const manifest = JSON.parse(readFileSync(file, "utf8"));
  if ([manifest, ...(manifest.plugins ?? [])].some((entry) => "version" in entry)) {
    report(file, "must not have a version, or people stop getting updates until it changes");
  }
}

function markdownFiles(folder: string): string[] {
  return readdirSync(folder, { withFileTypes: true }).flatMap((entry) => {
    const path = join(folder, entry.name);
    // Symlinks are neither files nor folders here, so .agents/skills isn't checked twice.
    if (entry.isDirectory()) {
      const skipped = [".git", "node_modules"].includes(entry.name) || WORKSPACE.test(entry.name) || path === WORKTREES;
      return skipped ? [] : markdownFiles(path);
    }
    return entry.isFile() && entry.name.endsWith(".md") ? [path] : [];
  });
}

const skills = readdirSync(skillsFolder, { withFileTypes: true })
  .filter((entry) => entry.isDirectory() && !WORKSPACE.test(entry.name))
  .map((entry) => entry.name);
const agents = readdirSync(agentsFolder).filter((name) => name !== ".gitkeep");
const documents = markdownFiles(root);

skills.forEach((name) => checkSkill(join(skillsFolder, name, "SKILL.md"), name));
skills.forEach(checkEvals);
skills.forEach((name) => checkIndexed(name, skills));
checkSkill(skillTemplate, "my-skill");
agents.forEach(checkAgent);
documents.forEach(checkLinks);
["plugin.json", "marketplace.json"].forEach(checkNoVersion);

if (errors.length > 0) {
  console.error(errors.join("\n"));
  console.error(`\n${errors.length} ${errors.length === 1 ? "problem" : "problems"} found`);
  process.exitCode = 1;
} else {
  console.log(
    `Checked ${skills.length} skills, ${agents.length} agents and ${documents.length} Markdown files. No problems found.`,
  );
}
