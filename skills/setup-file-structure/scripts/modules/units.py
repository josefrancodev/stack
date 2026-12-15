"""Units of a monorepo: services, apps and the libraries each group shares.

A unit is a folder and a README. Its contents belong to the project's own tooling.
"""

from .core import UNIT_AREAS, check_unit_name, render

# What a library's README says about who uses it, by the group it serves.
LIB_CONSUMERS = {"services": "services", "apps": "apps"}


def plan_unit_areas(plan):
    """The four folders that hold units. They exist even before the first unit does."""
    for area in UNIT_AREAS:
        plan.add_folder(area)


def plan_service(plan, name):
    check_unit_name(name)
    plan.add_file("services/{}/README.md".format(name), render("units/service-README.md.tmpl", {"name": name}))


def plan_app(plan, name):
    check_unit_name(name)
    plan.add_file("apps/{}/README.md".format(name), render("units/app-README.md.tmpl", {"name": name}))


def plan_lib(plan, group, name):
    check_unit_name(name)
    values = {"name": name, "consumers": LIB_CONSUMERS[group]}
    plan.add_file("libs/{}/{}/README.md".format(group, name), render("units/lib-README.md.tmpl", values))
