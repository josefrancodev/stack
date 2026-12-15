#!/usr/bin/env python3
"""Scaffold a repository's folders and root files.

It only adds. A file that exists is skipped, and nothing is deleted, moved or overwritten.
It asks no questions, reads no clock and uses no network: the same flags give the same files.

Run it with --dry-run first, show the user the list, and run it again without the flag after a yes.

    python3 scaffold.py init --kind monorepo --name Shop --description "An online shop." \
        --service order-api --app web --dry-run
"""

import argparse
import sys

if sys.version_info < (3, 8):
    sys.exit("This script needs Python 3.8 or later. This is Python {}.{}.".format(*sys.version_info[:2]))

# Keep the skill's folder clean: no __pycache__ next to the modules.
sys.dont_write_bytecode = True

from modules import areas, docs, root, units
from modules.core import KINDS, UNIT_AREAS, Plan, ScaffoldError, areas_for


def add_common(parser):
    parser.add_argument("--target", default=".", help="the repository's root folder, which must exist (default: the current folder)")
    parser.add_argument("--dry-run", action="store_true", help="list what would be created, and write nothing")


def add_kind(parser):
    parser.add_argument("--kind", required=True, choices=KINDS, help="monorepo: many projects. single: one project")
    parser.add_argument("--infra", action="store_true", help="single only: add infra/. A monorepo always has it")


def add_root(parser):
    add_kind(parser)
    parser.add_argument("--name", required=True, help="the repository's name, as its README titles it")
    parser.add_argument("--description", required=True, help="one sentence on what the repository is")
    parser.add_argument(
        "--with", dest="extras", action="append", default=[], metavar="EXTRA",
        help="an optional root file, repeatable or comma-separated: " + ", ".join(root.EXTRAS),
    )
    parser.add_argument("--contact", help="where security and conduct reports go. Needed by security and code-of-conduct")
    parser.add_argument("--codeowner", help="the default reviewer, such as @org/team. Needed by codeowners")


def split_extras(values):
    return [item.strip() for value in values for item in value.split(",") if item.strip()]


def plan_root(plan, args):
    root.plan_root(
        plan, args.kind, args.infra, args.name, args.description,
        split_extras(args.extras), args.contact, args.codeowner,
    )


def run_init(plan, args):
    monorepo = args.kind == "monorepo"
    if not monorepo and (args.service or args.app or args.service_lib or args.app_lib):
        raise ScaffoldError("--service, --app, --service-lib and --app-lib need --kind monorepo. A single repository holds one project.")

    plan_root(plan, args)
    docs.plan_docs(plan)
    areas.plan_ci(plan)
    if monorepo or args.infra:
        areas.plan_infra(plan)
    if monorepo:
        units.plan_unit_areas(plan)
        for name in args.service:
            units.plan_service(plan, name)
        for name in args.app:
            units.plan_app(plan, name)
        for name in args.service_lib:
            units.plan_lib(plan, "services", name)
        for name in args.app_lib:
            units.plan_lib(plan, "apps", name)


def run_check(args):
    """Confirm that everything init creates for this kind is there. Optional root files aren't checked."""
    plan = Plan(args.target)
    if not plan.target.is_dir():
        raise ScaffoldError("The target folder {} doesn't exist.".format(plan.target))

    docs.plan_docs(plan)
    areas.plan_ci(plan)
    if args.kind == "monorepo" or args.infra:
        areas.plan_infra(plan)
    expected = sorted(set(root.REQUIRED) | set(plan.files))
    missing = [path for path in expected if not (plan.target / path).is_file()]

    if args.kind == "monorepo":
        for area in UNIT_AREAS:
            # Only the area is checked. What a unit holds belongs to its own project.
            if not (plan.target / area).is_dir():
                missing.append(area + "/")

    for path in sorted(missing):
        print("missing  {}".format(path))
    areas_text = ", ".join(areas_for(args.kind, args.infra))
    if missing:
        print("\n{} missing for a {} repository ({}).".format(len(missing), args.kind, areas_text))
        return 1
    print("The structure of a {} repository is complete ({}).".format(args.kind, areas_text))
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True, metavar="command")

    init = commands.add_parser("init", help="create the whole structure for a repository kind")
    add_common(init)
    add_root(init)
    init.add_argument("--service", action="append", default=[], metavar="NAME", help="a first service, repeatable")
    init.add_argument("--app", action="append", default=[], metavar="NAME", help="a first app, repeatable")
    init.add_argument("--service-lib", action="append", default=[], metavar="NAME", help="a first library for services, repeatable")
    init.add_argument("--app-lib", action="append", default=[], metavar="NAME", help="a first library for apps, repeatable")

    only_root = commands.add_parser("root", help="create only the root files")
    add_common(only_root)
    add_root(only_root)

    for name, text in (("docs", "docs/, with adrs/ and arc42/"), ("ci", "ci/"), ("infra", "infra/")):
        add_common(commands.add_parser(name, help="create only " + text))

    for name, text in (("service", "services/<name>/"), ("app", "apps/<name>/")):
        unit = commands.add_parser(name, help="add " + text)
        add_common(unit)
        unit.add_argument("names", nargs="+", metavar="NAME")

    lib = commands.add_parser("lib", help="add libs/services/<name>/ or libs/apps/<name>/")
    add_common(lib)
    lib.add_argument("--for", dest="group", required=True, choices=("services", "apps"), help="who shares the library")
    lib.add_argument("names", nargs="+", metavar="NAME")

    check = commands.add_parser("check", help="confirm that the structure of a kind is complete")
    check.add_argument("--target", default=".", help="the repository's root folder (default: the current folder)")
    add_kind(check)
    return parser


def main():
    args = build_parser().parse_args()
    try:
        if args.command == "check":
            return run_check(args)

        plan = Plan(args.target)
        if args.command == "init":
            run_init(plan, args)
        elif args.command == "root":
            plan_root(plan, args)
        elif args.command == "docs":
            docs.plan_docs(plan)
        elif args.command == "ci":
            areas.plan_ci(plan)
        elif args.command == "infra":
            areas.plan_infra(plan)
        elif args.command == "service":
            for name in args.names:
                units.plan_service(plan, name)
        elif args.command == "app":
            for name in args.names:
                units.plan_app(plan, name)
        elif args.command == "lib":
            for name in args.names:
                units.plan_lib(plan, args.group, name)
        return plan.apply(args.dry_run)
    except ScaffoldError as error:
        print("error: {}".format(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
