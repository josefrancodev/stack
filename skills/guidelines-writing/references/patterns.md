# Patterns in machine-written text

Use this when reviewing or rewriting existing text. The main skill file holds the rules for writing; this file is the longer list of what to look for.

The patterns are ordered by how rarely a careful writer would use them on purpose. The first group justifies an edit on one sighting. Those marked "weak alone" need other tells in the same passage before you change anything.

When rewriting, keep every fact, name, number, date and quotation. Check for them afterwards.

## Staging instead of stating

The sentence signals that something matters, and adds no fact.

- **False contrast.** "It's not about speed. It's about trust." Also "more than just", "not only … but", "rather than simply". Fix: state the second half alone, with a fact.
- **Curtain line.** A short sentence or fragment that ends a paragraph by repeating it. "And it works." "Simple as that." Fix: delete it.
- **Fake depth.** A saying that sounds wise and commits to nothing. "Good design is invisible." "Code is read more than it is written." Fix: delete it, or replace it with the actual claim.
- **Run-up.** A sentence that promises the point. "Here's what most people miss." "So what's the catch?" Fix: start with the point.
- **Arguing with no one.** "You might think X. But actually…", "Contrary to popular belief", "Many people assume". Fix: if nobody in the text said X, remove it.
- **Question and answer.** "The result? A 40% drop." Fix: "The result was a 40% drop."
- **False range.** "From startups to enterprises", "from design to deployment", where the two ends sit on no real scale and nothing between them is meant. Fix: name the actual cases, or cut it.

## Rhythm by rule

- **Threes.** Three adjectives, three clauses or three bullets, where the third is the weakest. Fix: keep the items that are real.
- **Repeated openings.** Three sentences in a row that start the same way for effect. Fix: join them.
- **Dashes as glue.** More than one per paragraph, or pairs around an aside. Fix: comma, full stop, colon or brackets, or reorder the sentence.
- **Same-shape paragraphs.** Every paragraph is a claim, two supports and a closer. Fix: let length follow content.
- **Hyphenated pairs** *(weak alone)*. "Fast-growing, community-driven, developer-first". Fix: one plain description.
- **Missing subject** *(weak alone)*. "Mistakes were made", "it was decided". Fix: say who.
- **Synonyms for variety.** The same thing is "the server", then "the backend", then "the service". Fix: pick one name and repeat it.
- **Adverbs instead of facts** *(weak alone)*. "Significantly faster", "greatly simplifies", "truly unique". Fix: give the number, use a stronger verb, or cut the adverb.

## Inflation

- **Significance.** "Marks a pivotal moment", "plays a crucial role", "a testament to". Fix: say what happened.
- **Vague association.** "Is closely tied to", "reflects broader trends", "speaks to". Fix: say what the link is, or remove it.
- **Trailing -ing phrase.** A clause at the end of a sentence that claims an effect. "…, highlighting the need for change." "…, ensuring a smooth experience." Fix: delete it, or give the effect its own sentence with evidence.
- **Sales language.** "Seamless", "effortless", "world-class", "best-in-class". Fix: what it does, for whom, and a number.
- **Borrowed authority.** "Experts say", "research shows", "widely regarded as". Fix: name the source, or drop the claim.
- **Avoiding plain verbs** *(weak alone)*. "Serves as", "functions as", "boasts". Fix: "is", "has".
- **Figurative language.** Metaphors and sayings where a literal phrase exists, and code given human traits: "the function knows", "the linter wants", "the build fights you". Fix: name the mechanism. "The function reads the flag."
- **Generic sentence.** A sentence that would fit unchanged in another project's docs, such as "Performance matters to every team." Fix: make it about this project, or cut it.
- **Both sides, no view.** "While X has benefits, it also has challenges." Fix: say which matters here.

## Formatting by rule

- **Bold as decoration.** Bold phrases scattered through paragraphs, or every bullet starting with a bold label that the sentence then repeats. Fix: keep bold for real labels and warnings.
- **Title Case Headings,** and headings written as slogans. Fix: sentence case, and say what the section holds.
- **Emojis** as bullets, in headings or as sign-offs. Fix: remove them.
- **Lists for everything.** Connected reasoning chopped into bullets. Fix: write a paragraph.
- **A table for one dimension.** Fix: a list.
- **Curly quotes** *(weak alone)*, in text that will be pasted as plain text or code. Fix: straight quotes.

## Leftovers from the chat and the draft

- **Chat wrapper.** "Certainly! Here's…", "I hope this helps". Fix: remove it. One sighting is enough.
- **Knowledge disclaimers.** "As of my last update", "I don't have access to". Fix: remove it, and check the fact.
- **Heading repeated.** The first sentence under a heading restates the heading. Fix: start with the content.
- **Writing about the document.** "This guide will walk you through", "In this section we cover". Fix: do it.
- **Praise or agreement opener.** "You're right", "Good catch", "Great point", at the start of a reply. Fix: start with the answer.
- **Telegraphic prose.** Dropped articles and verbs, arrows and shorthand in running text: "Config → loaded at start, w/ defaults". Fix: write the whole sentence. Notes and commit subjects can stay terse.
- **Placeholders.** "[Your name]", "TODO", "lorem". Fix: fill them in, or ask.
- **Summary of what was just said,** at the end of a short text. Fix: remove it.

## Wrong reader

- **Explaining what the reader knows.** A reply to an engineer that defines an API. Fix: start where their knowledge ends.
- **The answer comes last.** Background, then options, then the decision. Fix: decision first.
- **Even coverage.** Every point gets the same weight, though one matters. Fix: lead with it, and shorten the rest.

## How to rewrite

1. Read the whole text and mark the patterns, strongest first. Look at paragraphs as well as sentences.
2. For each marked sentence, ask what fact it carries. Keep the fact, and write a new sentence around it. If it carries none, delete it.
3. Where the text is generic, add a detail you know to be true. If you don't have one, ask or simplify.
4. Check the facts against the original.
5. Read the result once more. A rewrite often brings in new tells, mostly curtain lines and threes.

## When to leave text alone

- It was written by a person in their own voice, and has one weak tell.
- It is informal: a chat message, a review, a rant.
- It is a quotation, a legal text or a standard.
- The person asked for a light edit. Fix what they asked for.
