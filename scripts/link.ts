// Links the skills and agents into the home folder.
// Usage: pnpm run link [--dry-run] [--undo]

import { existsSync, lstatSync, mkdirSync, readdirSync, readlinkSync, symlinkSync, unlinkSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, resolve, sep } from "node:path";
import { parseArgs } from "node:util";

const root = resolve(import.meta.dirname, "..");
const skillsSource = join(root, "skills");
const agentsSource = join(root, "agents");

const home = homedir();
const skillsTarget = join(home, ".agents", "skills");
// There is no shared folder for agents. Claude Code gets them from the plugin, and Codex needs another format.
const agentTargets = [
  { tool: "OpenCode", folder: join(home, ".config", "opencode") },
  { tool: "Cursor", folder: join(home, ".cursor") },
].map((target) => ({ ...target, path: join(target.folder, "agents") }));
const linkFolders = [skillsTarget, ...agentTargets.map(({ path }) => path)];

const { values: options } = parseArgs({
  options: {
    "dry-run": { type: "boolean", default: false },
    undo: { type: "boolean", default: false },
  },
});
const dryRun = options["dry-run"];

let changes = 0;
let conflicts = 0;

/** Where a symlink points, or undefined if the path is missing or is not a symlink. */
function linkTarget(path: string): string | undefined {
  const stats = lstatSync(path, { throwIfNoEntry: false });
  return stats?.isSymbolicLink() ? resolve(dirname(path), readlinkSync(path)) : undefined;
}

/** A link is ours if it points into this repository, even if what it pointed to is gone. */
function isOurs(path: string): boolean {
  const target = linkTarget(path);
  return target !== undefined && (target + sep).startsWith(root + sep);
}

function link(source: string, path: string): void {
  if (linkTarget(path) === source) {
    console.log(`unchanged  ${path}`);
    return;
  }
  if (lstatSync(path, { throwIfNoEntry: false })) {
    console.error(`conflict   ${path} already exists, so it was left alone`);
    conflicts++;
    return;
  }
  if (!dryRun) {
    mkdirSync(dirname(path), { recursive: true });
    // Windows needs "junction" to link a folder without special rights. Other systems ignore the type.
    symlinkSync(source, path, lstatSync(source).isDirectory() ? "junction" : "file");
  }
  console.log(`link       ${path} -> ${source}`);
  changes++;
}

function unlink(path: string): void {
  if (!dryRun) unlinkSync(path);
  console.log(`remove     ${path}`);
  changes++;
}

function ourLinksIn(folder: string): string[] {
  if (!existsSync(folder)) return [];
  return readdirSync(folder)
    .map((name) => join(folder, name))
    .filter(isOurs);
}

function skip(tool: string, folder: string): void {
  console.log(`skip       ${tool} (${folder} doesn't exist)`);
}

if (options.undo) {
  linkFolders.flatMap(ourLinksIn).forEach(unlink);
} else {
  // Links to skills and agents that have since been renamed or removed.
  linkFolders
    .flatMap(ourLinksIn)
    .filter((path) => !existsSync(path))
    .forEach(unlink);

  const skills = readdirSync(skillsSource).filter((name) => existsSync(join(skillsSource, name, "SKILL.md")));
  if (skills.length === 0) console.log("There are no skills to link yet.");
  for (const name of skills) link(join(skillsSource, name), join(skillsTarget, name));

  const agents = readdirSync(agentsSource).filter((name) => name.endsWith(".md"));
  if (agents.length === 0) console.log("There are no agents to link yet.");
  else {
    for (const { tool, folder, path } of agentTargets) {
      if (!existsSync(folder)) skip(tool, folder);
      else for (const name of agents) link(join(agentsSource, name), join(path, name));
    }
  }
}

console.log(`\n${changes} ${changes === 1 ? "change" : "changes"}${dryRun ? " to make (dry run)" : ""}`);
if (conflicts > 0) process.exitCode = 1;
