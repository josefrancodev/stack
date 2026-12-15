"""The files in the repository's root."""

from .core import ScaffoldError, areas_for, check_value, layout, render

# Optional root files, by the name used with --with.
EXTRAS = ("security", "code-of-conduct", "codeowners", "changelog")

# The files every repository gets. check uses this list.
REQUIRED = (".editorconfig", ".gitattributes", ".gitignore", "CONTRIBUTING.md", "README.md")


def plan_root(plan, kind, infra, name, description, extras, contact, codeowner):
    name = check_value("--name", name)
    description = check_value("--description", description)

    unknown = sorted(set(extras) - set(EXTRAS))
    if unknown:
        raise ScaffoldError("--with doesn't know '{}'. Choose from: {}.".format(unknown[0], ", ".join(EXTRAS)))
    if ("security" in extras or "code-of-conduct" in extras) and not contact:
        raise ScaffoldError("--contact is required with 'security' or 'code-of-conduct': the address that reports go to.")
    if "codeowners" in extras and not codeowner:
        raise ScaffoldError("--codeowner is required with 'codeowners': a handle such as @org/team, or an email address.")

    values = {
        "name": name,
        "description": description,
        "layout": layout(areas_for(kind, infra)),
    }

    plan.add_file(".editorconfig", render("root/editorconfig.tmpl"))
    plan.add_file(".gitattributes", render("root/gitattributes.tmpl"))
    plan.add_file(".gitignore", render("root/gitignore.tmpl"))
    plan.add_file("README.md", render("root/README.md.tmpl", values))
    plan.add_file("CONTRIBUTING.md", render("root/CONTRIBUTING.md.tmpl", values))

    if "security" in extras:
        plan.add_file("SECURITY.md", render("root/SECURITY.md.tmpl", {"contact": check_value("--contact", contact)}))
    if "code-of-conduct" in extras:
        plan.add_file(
            "CODE_OF_CONDUCT.md", render("root/CODE_OF_CONDUCT.md.tmpl", {"contact": check_value("--contact", contact)})
        )
    if "codeowners" in extras:
        plan.add_file("CODEOWNERS", render("root/CODEOWNERS.tmpl", {"codeowner": check_value("--codeowner", codeowner)}))
    if "changelog" in extras:
        plan.add_file("CHANGELOG.md", render("root/CHANGELOG.md.tmpl"))
