---
name: ask
description: Answers a question about the code or the project from what the repository shows, without changing anything. Use only when the user asks for it by name. Never use it on your own.
disable-model-invocation: true
---

# Ask

Answer the user's question from evidence, and leave the repository exactly as it was.

The user called this to understand something, not to have it changed. Edit, create and delete nothing, and run only commands that read. If the answer shows that work is needed, say so and stop there: the user decides whether to start it.

## Explain

1. Say the question back to yourself in one sentence. If it could mean two different things, answer the likelier one, and say how the other reading would change the answer.
2. Read before you answer. Search the code, the docs and the history for what settles the question, and follow the real path through the code instead of guessing from names.
3. Keep apart what you checked and what you infer. "The handler retries three times (`src/queue/worker.ts:41`)" is checked. "It was probably added for the flaky upstream" is a guess, so label it as one.
4. If you can't find the answer, say what you looked at and what is missing. A confident wrong answer costs the user more than "I don't know".

## Prepare the output

- Put the answer first, in one or two sentences. The reasoning comes after it, for the reader who wants it.
- Point to the evidence by file and line, so the user can check it.
- Use the words of the question and of the code. Don't invent labels for things that already have names.
- Match the length to the question. A yes or no question gets a short answer.
- End with what you could not confirm, if anything. Leave out offers and summaries of what you just said.

## Example

Input:

```text
why do we debounce the search box twice?
```

Output:

```text
It is debounced once, not twice. The second timer you see is a request timeout.

- `src/search/SearchBox.tsx:22` debounces the input by 300 ms.
- `src/search/api.ts:14` sets a 5 s timeout on the request. It uses the same `setTimeout` pattern, which makes it look like a second debounce.

I could not find why 300 ms was chosen: the commit that added it gives no reason.
```
