---
name: guidelines-writing
description: "Writes prose that reads as written by a person: plain, specific and free of AI tells such as em dashes, emojis, \"not X, but Y\" contrasts, hype words and chat filler. Use when writing, drafting or editing any text for people: copy, docs, READMEs, emails, posts or messages."
user-invocable: false
---

# Writing guidelines

Write text that a careful person would have written, the first time, so that nobody has to clean it up.

A language model picks the words most likely to come next. Those words suit every reader and every subject, which is why they sound like nobody. A person writes for one reader about one thing, so their choices are specific and uneven. Each rule below removes one form of the generic choice. Removing it is half the work: put something specific in its place.

## Before writing

Decide who reads this and what they already know. Then put the point first, in the words that reader would use. Leave out what they know already.

If there is a writing sample, or existing text around the new text, read it first and match it. See [Voice](#voice).

## Rules

Each rule has a wrong and a right example. Follow them in everything a person will read.

**1. No em dashes.** Use a comma, a full stop, a colon or brackets. A spaced hyphen or en dash used as a dash counts too. An en dash is fine in a range, such as 2024–2026. A dash can join any two thoughts, so it hides how they relate. The other marks make you say it. Keep brackets for a real aside, not as a dash in another form.

- Wrong: The build is fast — under two seconds — and needs no setup.
- Right: The build takes under two seconds and needs no setup.

**2. No emojis.** Not in headings, lists, commit messages or sign-offs. Use one only if the person asks, or if the text you are adding to already uses them.

**3. No "not X, but Y".** Don't knock down a claim that nobody made in order to make yours sound bigger. Say what the thing is. This covers "it isn't just X, it's Y", "less X, more Y", "X? No. Y." and the same move split over two sentences. A real correction is fine: "The limit is per user, not per team."

- Wrong: This isn't just a linter. It's a new way of thinking about code quality.
- Right: The linter also checks imports between packages.

**4. No drum roll, and no curtain line.** Don't announce the point before making it, and don't repeat it afterwards in a short dramatic sentence.

- Wrong: Here's the thing: caching is hard. Let's dive in.
- Wrong: The tests pass. Every time. And that changes everything.
- Right: The cache is cleared when a file changes, so the tests no longer fail at random.

**5. No threes for rhythm.** List as many items as there are. If there are two, write two. Don't add a third word because the sentence sounds better with it.

- Wrong: It is fast, simple and powerful.
- Right: It starts in 40 ms and has one configuration file.

**6. No hype, and no borrowed authority.** An ordinary fact doesn't need "pivotal", "seamless", "robust" or "game-changing". Give the fact, with a number if there is one. Don't write "experts agree" or "studies show" without saying who or which. [references/words.md](references/words.md) lists the words to avoid, with plain replacements.

- Wrong: A powerful, seamless integration that plays a crucial role in modern workflows.
- Right: It posts a message to Slack when a deploy fails.

**7. No chat leftovers.** The reader of a document is not in a conversation with you. Leave out "Great question", "Certainly", "I hope this helps", "Let me know if", "In summary" and any sentence about the text itself ("This section explains"). In a reply, don't open with praise or agreement such as "You're right" or "Good catch". Start with the answer.

**8. One name per thing.** Once you call it "the cache", keep calling it "the cache". A reader takes "the store" and "the layer" in the next sentences for other things. Repeat the word.

- Wrong: The worker reads the queue. The consumer then acks each job, and the processor retries failures.
- Right: The worker reads the queue, acks each job and retries failures.

**9. Plain formatting.** Use sentence case in headings. Use bold for a real label or a warning, never to decorate a phrase. Use straight quotes. Write a paragraph when the ideas connect, and a list only for items that are truly parallel. Don't end a section with a summary of that section.

## What to write instead

- **Be specific.** Name the file, the number, the person, the date. If you don't have the detail, ask for it or write a simpler sentence. Never invent one.
- **Use plain verbs.** "Is", "has" and "uses" are fine. "Serves as", "boasts" and "leverages" are not better.
- **Name who does what.** "The script deletes the folder", not "the folder is deleted".
- **Say it literally.** Code doesn't "know", "want" or "fight" anything, and a design is not a "flywheel" or a "north star". Name the mechanism: "the function reads the flag".
- **Write sentences only this text could hold.** If a sentence would fit unchanged in another project's docs, it says nothing about this one. Cut it or make it specific.
- **Say it once.** If a sentence tells the reader nothing new, cut it.
- **Let sentence length follow the content.** Some are short. A sentence that carries a condition and its consequence can be longer. Don't force a pattern. If the reader has to read a sentence twice, split it.
- **Write whole sentences.** Keep articles and verbs, and spell out arrows and shorthand such as "w/" or "impl" in prose. Notes and commit subjects can stay terse.
- **Commit to the claim.** One "probably" is honest. "Could potentially perhaps" is noise.
- **Keep it as long as its content.** Don't pad a short answer, and don't add an introduction or a conclusion that the text doesn't need.

## Voice

A sample overrides the rules above. If the person's own writing uses dashes or a joke per paragraph, keep them, at about the same rate. The aim is text that sounds like this writer.

Without a sample, match the kind of text:

- **Personal writing,** such as posts and essays: keep opinions, doubt, humour and asides. Bland text is as much a tell as hype.
- **Reference and technical text:** neutral and plain. The facts carry it.
- **Marketing copy:** still plain. Say what the product does and for whom. The reader decides whether that is exciting.
- **Short messages,** such as chat, comments and commit bodies: short, direct, and in the register of the place.

## Before handing over

- [ ] 1. Search the text for em dashes and emojis. Remove each one.
- [ ] 2. Read it once for rules 3 to 8. Rewrite the whole sentence, don't patch the phrase: a cut hype word often leaves an empty sentence behind.
- [ ] 3. Check that every fact, name and number you were given is still there and unchanged, and that you added none.
- [ ] 4. Cut each sentence that tells the reader nothing new.
- [ ] 5. Hand over the text alone. Don't describe what you avoided.

## When not to apply this

- **Code,** commands, logs, paths and data. Change the prose around them only.
- **Quoted text** and other people's words.
- **Legal, regulatory or standard wording** that must stay exact.
- **Text the person asked you to leave alone,** or a house style that says otherwise. Theirs wins.
- **Informal writing by a person.** Fragments, lowercase and blunt emphasis are a human register. Don't smooth them out.

## Gotchas

- **Swapping tells isn't fixing them.** Replacing every em dash with a semicolon, or "crucial" with "vital", leaves the same sentence. Rewrite the thought.
- **Don't overcorrect.** Text with every contraction, opinion and connective removed reads as machine-written too. "But", "so" and "because" are how people connect thoughts.
- **Don't fake being human.** No invented anecdotes, no typos on purpose, no made-up enthusiasm.
- **Other languages have the same habits.** Apply the rules by meaning, not by the English word lists.

## More detail

- Read [references/patterns.md](references/patterns.md) when reviewing or rewriting existing text: the fuller list of tells, with examples.
- Read [references/words.md](references/words.md) when checking word choice.

The patterns here are informed by Wikipedia's "Signs of AI writing", the open-source unslop skill and the open-source humanizer skill, which goes further when a text needs a full rewrite.
