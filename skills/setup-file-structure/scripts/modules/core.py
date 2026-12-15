"""Shared parts: the plan of files to create, the templates and the layout of each repository kind.

Nothing in this package deletes, moves or overwrites. A file that exists is skipped.
"""

import os
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent.parent / "assets"

KINDS = ("monorepo", "single")

# Lowercase letters, digits and single hyphens, so a name is safe as a folder on every system.
UNIT_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Each area: its path as shown to readers, and what belongs there.
AREAS = {
    "services": ("services/<service-name>/", "one folder per backend service."),
    "libs/services": ("libs/services/<lib-name>/", "libraries shared by services."),
    "apps": ("apps/<app-name>/", "one folder per client application."),
    "libs/apps": ("libs/apps/<lib-name>/", "libraries shared by apps."),
    "docs": ("docs/", "documentation: decision records in `docs/adrs/`, the architecture in `docs/arc42/`."),
    "ci": ("ci/", "pipeline scripts and shared steps."),
    "infra": ("infra/", "infrastructure as code."),
}

MONOREPO_AREAS = ("services", "libs/services", "apps", "libs/apps", "docs", "ci", "infra")
UNIT_AREAS = ("services", "libs/services", "apps", "libs/apps")


# How a conflict reads when something that isn't a folder sits where a folder is needed.
BLOCKED = " exists and is not a folder"


class ScaffoldError(Exception):
    """A problem the caller can fix. The message says how."""


def areas_for(kind, infra):
    """The areas a repository kind has, in the order they are listed to readers."""
    if kind == "monorepo":
        return MONOREPO_AREAS
    return ("docs", "ci", "infra") if infra else ("docs", "ci")


def layout(areas):
    """The Markdown list that describes the areas, for README.md and CONTRIBUTING.md."""
    return "\n".join("- `{}`: {}".format(*AREAS[area]) for area in areas)


def check_value(flag, value):
    """Values go into templates as they are, so they must be one line and hold no placeholder."""
    if not value.strip():
        raise ScaffoldError("{} must not be empty.".format(flag))
    if "\n" in value or "\r" in value or "{{" in value or "}}" in value:
        raise ScaffoldError("{} must be one line, without '{{{{' or '}}}}'.".format(flag))
    return value.strip()


def check_unit_name(name):
    if not UNIT_NAME.match(name):
        raise ScaffoldError(
            "'{}' is not a valid name. Use lowercase letters, digits and single hyphens, such as 'order-api'.".format(name)
        )
    return name


def read_asset(relative):
    path = ASSETS / relative
    try:
        return path.read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError as error:
        raise ScaffoldError("Can't read the template {}: {}. The skill's assets folder is incomplete.".format(path, error))


def render(relative, values=None):
    """Fill a template's {{placeholders}}. A placeholder without a value is an error, never left in the output."""
    text = read_asset(relative)
    for key, value in (values or {}).items():
        text = text.replace("{{" + key + "}}", value)
    missing = re.search(r"\{\{(\w+)\}\}", text)
    if missing:
        raise ScaffoldError("The template {} needs a value for '{}'.".format(relative, missing.group(1)))
    return text


class Plan:
    """The files and folders to create under one target folder."""

    def __init__(self, target):
        self.target = Path(target)
        self.files = {}
        self.folders = set()

    def add_file(self, relative, content):
        self.files[relative] = content

    def add_folder(self, relative):
        """A folder that must exist. Git doesn't track empty folders, so an empty one gets a .gitkeep."""
        self.folders.add(relative)

    def _with_gitkeeps(self):
        files = dict(self.files)
        for folder in sorted(self.folders):
            planned = any(path.startswith(folder + "/") for path in files)
            on_disk = self.target / folder
            has_content = on_disk.is_dir() and any(on_disk.iterdir())
            if not planned and not has_content:
                files[folder + "/.gitkeep"] = ""
        return files

    def actions(self):
        """Each planned file with what will happen to it: create, skip or conflict. Sorted by path."""
        result = []
        for relative, content in sorted(self._with_gitkeeps().items()):
            result.append((relative, content) + self._action(relative))
        return result

    def _action(self, relative):
        parts = relative.split("/")
        current = self.target
        for part in parts[:-1]:
            current = current / part
            if os.path.lexists(str(current)) and (current.is_symlink() or not current.is_dir()):
                return ("conflict", current.relative_to(self.target).as_posix() + BLOCKED)
        path = self.target / relative
        if not os.path.lexists(str(path)):
            return ("create", "")
        if path.is_dir() and not path.is_symlink():
            return ("conflict", "a folder has this name")
        return ("skip", "already exists")

    def apply(self, dry_run):
        """Print every action, then write the new files. With a conflict, write nothing. Returns the exit code."""
        if not self.target.is_dir():
            raise ScaffoldError("The target folder {} doesn't exist. Create it first.".format(self.target))

        actions = self.actions()
        counts = {"create": 0, "skip": 0, "conflict": 0}
        blocked = {}
        for relative, _, action, reason in actions:
            counts[action] += 1
            if action == "conflict" and reason.endswith(BLOCKED):
                # One line per blocking path, however many files it stops.
                blocked[reason] = blocked.get(reason, 0) + 1
                continue
            print("{:<9}{}{}".format(action, relative, " ({})".format(reason) if reason else ""))
        for reason, count in sorted(blocked.items()):
            print("conflict {}, which blocks {} planned {}".format(reason, count, "file" if count == 1 else "files"))
        print("\n{} to create, {} skipped, {} in conflict.".format(counts["create"], counts["skip"], counts["conflict"]))

        if counts["conflict"]:
            print("Nothing was written. Tell the user about each conflict and ask what to do. Don't remove or rename anything.")
            return 1
        if dry_run:
            print("Dry run: nothing was written.")
            return 0

        for relative, content, action, _ in actions:
            if action != "create":
                continue
            path = self.target / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            try:
                # "x" fails if the file appeared since the check, so nothing is ever overwritten.
                with open(str(path), "x", encoding="utf-8", newline="\n") as handle:
                    handle.write(content)
            except FileExistsError:
                print("skip     {} (appeared while writing)".format(relative))
        print("Done.")
        return 0
