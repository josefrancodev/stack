"""The docs area: decision records and the arc42 sections."""

from .core import read_asset, render

# The twelve arc42 sections: file name, title, and what to write there.
ARC42 = (
    ("01-introduction-and-goals", "Introduction and goals", "What the system is for, its main quality goals and who its stakeholders are."),
    ("02-architecture-constraints", "Architecture constraints", "What limits the design: technical, organisational and legal constraints."),
    ("03-context-and-scope", "Context and scope", "The systems and people this one talks to, and where its boundary lies."),
    ("04-solution-strategy", "Solution strategy", "The few decisions that shape everything else, and why they were made."),
    ("05-building-block-view", "Building block view", "The parts of the system and how they depend on each other."),
    ("06-runtime-view", "Runtime view", "How the parts work together in the scenarios that matter."),
    ("07-deployment-view", "Deployment view", "Where the parts run, and on what infrastructure."),
    ("08-cross-cutting-concepts", "Cross-cutting concepts", "Rules that apply across parts, such as security, logging and error handling."),
    ("09-architecture-decisions", "Architecture decisions", "The decisions are recorded one per file in [../adrs/](../adrs/README.md). List the important ones here."),
    ("10-quality-requirements", "Quality requirements", "The quality goals as scenarios that can be tested."),
    ("11-risks-and-technical-debt", "Risks and technical debt", "Known risks and debt, in order of priority."),
    ("12-glossary", "Glossary", "The terms that people on the project must understand the same way."),
)


def plan_docs(plan):
    plan.add_file("docs/README.md", render("docs/README.md.tmpl"))
    plan.add_file("docs/adrs/README.md", render("docs/adrs-README.md.tmpl"))
    # The MADR template is copied as published. Its square brackets are for the person who fills it in.
    plan.add_file("docs/adrs/template.md", read_asset("docs/adr-template.md.tmpl"))

    sections = "\n".join(
        "{}. [{}]({}.md)".format(index, title, slug) for index, (slug, title, _) in enumerate(ARC42, start=1)
    )
    plan.add_file("docs/arc42/README.md", render("docs/arc42-README.md.tmpl", {"sections": sections}))
    for index, (slug, title, hint) in enumerate(ARC42, start=1):
        values = {"number": str(index), "title": title, "hint": hint}
        plan.add_file("docs/arc42/{}.md".format(slug), render("docs/arc42-section.md.tmpl", values))
