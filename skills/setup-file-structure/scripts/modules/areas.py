"""The ci and infra areas: a folder and a README that says what belongs there."""

from .core import render


def plan_ci(plan):
    plan.add_file("ci/README.md", render("areas/ci-README.md.tmpl"))


def plan_infra(plan):
    plan.add_file("infra/README.md", render("areas/infra-README.md.tmpl"))
