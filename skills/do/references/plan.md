# Plan

Turn the request into a goal, a way to check it and a short list of parts.

## Steps

1. **Read first.** Look at the code, tests and docs that the request touches before you plan. A plan made from the prompt alone is a guess.
2. **State the goal** in one sentence, in the user's terms. If the request could mean two things, pick the likelier one, and write the assumption into the plan and the output. The user reads the result later, so a question now stops the work until they are back.
3. **Name the check.** Say how you will know the goal is reached: a test that passes, a command and its output, a page that shows something. "It looks right" is not a check.
4. **Split into parts.** Each part takes one route: answer a question, fix a defect, implement a feature or refactor. Put them in the order they must land. If a structural change is needed to make room for a feature, the refactor is its own part and comes first.
5. **Show the plan** in a few lines: the goal, the check and the parts. Then start, without waiting for a yes. The only thing to wait for is an irreversible action, such as a force-push, deleting live data or sending a message: plan it as the last part, and ask before that part alone.

Keep the plan in the conversation. Don't write it to a file unless the user asks.

## Swarm

If the tool has subagents, hand independent parts to them so they run side by side. If it doesn't, do the parts in order.

- A part is independent when it touches no file that another running part touches, and needs no result from one.
- Give each subagent a complete brief, because it sees nothing of this conversation: the goal, its own part, the files to read, the rules that apply and what to send back.
- Parts that share files stay in sequence. Two agents that edit the same file undo each other's work.
- Don't swarm a small task. One or two parts are faster done directly, and a subagent's report loses detail.
- You answer for what comes back. Read the changes yourself before you verify.
