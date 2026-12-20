# How to use jfstack

Most of the skills load on their own, when the agent sees work that matches their description. Four are commands that only you can start. Two of them, `do` and `ask`, are how you hand over a piece of work or a question.

## Commands

| Command | Use it to | Changes files |
| :--- | :--- | :---: |
| `do <request>` | Get a piece of work done: a fix, a feature or a refactor, planned, verified and reported | Yes |
| `ask <question>` | Get an answer about the code or the project, from what the repository shows | No |
| `r-u-serious` | Stop an agent that has gone off the rails, and have it retrace its steps and propose the simplest fix | No |
| `reflect [focus]` | Store what the session taught in the repository's skills, agents and instruction files, so the next session starts with it | Yes |

How you type a command depends on the tool:

| Tool | Example |
| :--- | :--- |
| Claude Code, installed as a plugin | `/jfstack:do add a date filter to the orders list` |
| Claude Code, from a clone or inside this repository | `/do add a date filter to the orders list` |
| A tool with no slash commands for skills | `Use the do skill: add a date filter to the orders list` |

## The flow

```mermaid
flowchart TD
    askPrompt([User prompt]) --> ask[ask]
    doPrompt([User prompt]) --> do[do]

    do --> load[Load the rules, guidelines and principles]
    load --> plan[Plan]
    plan --> route{Route}

    route -- question --> explain[Explain]
    route -- defect --> fix[Fix a defect]
    route -- new behaviour --> feature[Implement a feature]
    route -- structural change --> refactor[Refactor]

    ask --> explain

    fix --> verify[Verify]
    feature --> verify
    refactor --> verify

    verify --> goal{Goal reached?}
    goal -- no --> route
    goal -- yes --> output([Output])
    explain --> output

    classDef terminal fill:#b2f2bb,stroke:#2f9e44,color:#1b4d2b
    classDef command fill:#ffec99,stroke:#f08c00,color:#7a4a00
    classDef step fill:#a5d8ff,stroke:#1971c2,color:#0b3d6b
    classDef decision fill:#d0bfff,stroke:#6741d9,color:#3b2a80

    class askPrompt,doPrompt,output terminal
    class ask,do command
    class load,plan,explain,fix,feature,refactor,verify step
    class route,goal decision
```

## `ask`

`ask` answers a question and leaves the repository exactly as it was. It edits, creates and deletes nothing, and runs only commands that read.

```mermaid
flowchart TD
    askPrompt([Your question]) --> ask[ask]
    ask --> read["Read the code, the docs and the history"]
    read --> found{Answer found?}
    found -- yes --> answer["Answer first, then the evidence by file and line"]
    found -- no --> missing[Say what was read and what is missing]
    answer --> workNeeded{Work needed?}
    workNeeded -- yes --> sayWork["Say so, and stop"]
    workNeeded -- no --> output([Output])
    sayWork --> output
    missing --> output

    classDef terminal fill:#b2f2bb,stroke:#2f9e44,color:#1b4d2b
    classDef command fill:#ffec99,stroke:#f08c00,color:#7a4a00
    classDef step fill:#a5d8ff,stroke:#1971c2,color:#0b3d6b
    classDef decision fill:#d0bfff,stroke:#6741d9,color:#3b2a80

    class askPrompt,output terminal
    class ask command
    class read,answer,missing,sayWork step
    class found,workNeeded decision
```

1. **Explain.** The agent reads the code, the docs and the history before it answers. It keeps what it checked apart from what it infers, and says so when it can't find the answer.
2. **Output.** The answer comes first, in one or two sentences, with the evidence by file and line after it.

If the answer shows that work is needed, `ask` says so and stops. Start that work with `do`.

```text
/jfstack:ask why do we debounce the search box twice?
```

## `do`

`do` takes a request from the prompt to a verified result. You read the result later, so it doesn't stop to ask: it decides, notes the decision and carries on.

```mermaid
flowchart TD
    doPrompt([Your request]) --> do[do]
    do --> load["Load the rules, guidelines and principles"]
    load --> plan["Plan: the goal, the check and the parts"]
    plan --> route{Route the next part}

    route -- question --> explain[Explain]
    route -- defect --> fix[Fix a defect]
    route -- new behaviour --> feature[Implement a feature]
    route -- structural change --> refactor[Refactor]

    fix --> verify[Verify]
    feature --> verify
    refactor --> verify

    verify --> goal{Goal reached?}
    goal -- yes --> output([Output])
    goal -- no --> rounds{Has the same thing failed for three rounds?}
    rounds -- no --> route
    rounds -- yes --> stopPart[Stop that part and log it]
    stopPart --> partsLeft{Other parts left?}
    partsLeft -- yes --> route
    partsLeft -- no --> output
    explain --> output

    classDef terminal fill:#b2f2bb,stroke:#2f9e44,color:#1b4d2b
    classDef command fill:#ffec99,stroke:#f08c00,color:#7a4a00
    classDef step fill:#a5d8ff,stroke:#1971c2,color:#0b3d6b
    classDef decision fill:#d0bfff,stroke:#6741d9,color:#3b2a80

    class doPrompt,output terminal
    class do command
    class load,plan,explain,fix,feature,refactor,verify,stopPart step
    class route,goal,rounds,partsLeft decision
```

1. **Load the rules, the guidelines and the principles,** in that order, and only the ones that match the work. The repository's own instructions come before all three.
2. **Plan.** The agent reads the code that the request touches, then states the goal, how it will check that the goal is reached, and the parts of the work.
3. **Route** each part by what changes for someone who uses the code:

   | The part is | Route |
   | :--- | :--- |
   | A question to answer | Explain |
   | Behaviour that differs from what was intended | Fix a defect |
   | Behaviour that doesn't exist yet | Implement a feature |
   | The same behaviour in a different structure | Refactor |

4. **Verify.** The agent runs the project's checks, exercises the change itself and reads the whole diff. A question that was only explained has nothing to verify, so it goes straight to the output.
5. **Check the goal.** If a part is left, or a check failed, the agent goes back to the route step with what is left. After three rounds in which the same thing still fails, it stops work on that part and reports it.
6. **Output.** The report gives the outcome, what changed, how it was verified, what is left and the decisions the agent made, so that you can overrule one.

`do` ends with a report. It doesn't commit, push or open a pull request unless you asked for that, and it asks before any action that can't be undone, such as a force-push or sending a message.

```text
/jfstack:do the export button on the reports page downloads an empty file, fix it
```

## What `do` loads

| Kind | What it is | Skills |
| :--- | :--- | :--- |
| Rules | The non-negotiables, which hold every time | [`rules`](../skills/rules/SKILL.md) and the `rules-*` skills |
| Guidelines | The default way to do a common kind of work | [`guidelines`](../skills/guidelines/SKILL.md) and the `guidelines-*` skills |
| Principles | Broad values for a choice that nothing more specific settles | [`principles`](../skills/principles/SKILL.md) and the `principles-*` skills |

Each of the three has an index that says which skills to load for which work. When two disagree, the order decides: the repository's own instructions, then rules, then guidelines, then principles.

## `reflect`

`reflect` looks back over the session and stores what it taught, so that the next session doesn't learn it again. Call it at the end of a session, or after you had to correct the agent. Text after the command is optional: it tells the agent what to reflect on first.

```mermaid
flowchart TD
    session(["The session, and your focus if you gave one"]) --> reflect[reflect]
    reflect --> collect[Collect the findings]
    collect --> readExisting["Read the existing skills, agents and instruction files, and drop what they already say"]
    readExisting --> worth{Anything worth keeping?}
    worth -- no --> nothing(["Say so, and change nothing"])
    worth -- yes --> place[Place each finding in the narrowest existing file]
    place --> change["Make the changes, by the repository's rules"]
    change --> validate[Run the repository's checks]
    validate --> held{Any finding that no existing file fits?}
    held -- yes --> askFirst[Ask you before creating a file for it]
    held -- no --> report([Report])
    askFirst --> report

    classDef terminal fill:#b2f2bb,stroke:#2f9e44,color:#1b4d2b
    classDef command fill:#ffec99,stroke:#f08c00,color:#7a4a00
    classDef step fill:#a5d8ff,stroke:#1971c2,color:#0b3d6b
    classDef decision fill:#d0bfff,stroke:#6741d9,color:#3b2a80

    class session,nothing,report terminal
    class reflect command
    class collect,readExisting,place,change,validate,askFirst step
    class worth,held decision
```

1. **Collect the findings.** The agent lists what a new agent would have needed to know at the start: your corrections, wrong guesses about the repository, steps that failed until it learnt how they work here, and instructions that were unclear or didn't load. It keeps only what would change what an agent does, will apply again and isn't already written down.
2. **Place each finding** in the narrowest existing file that loads when the finding matters: the instruction file, a skill or an agent.
3. **Ask before creating.** If no existing skill, agent or instruction file fits a finding, the agent stores the other findings and asks you in its report before it creates one.
4. **Make the changes** by the repository's own rules, with the skill-creator skill for skills if it is installed, and run the repository's checks.
5. **Report** each finding with the file it went to, the ones that wait for your answer, what it suggests and didn't change, such as a check that could enforce a rule, and the ones it dropped.

`reflect` changes only files that the repository owns, and it doesn't commit unless you asked. If the session taught nothing worth keeping, it says so and changes nothing.

```text
/jfstack:reflect the reviewer kept missing the docs, look at why
```

## `r-u-serious`

`r-u-serious` is for a session that has gone off the rails. The agent stops, treats your complaint as right until proven otherwise, and changes nothing until you agree to its proposal.

```mermaid
flowchart TD
    call([You call it]) --> rUSerious[r-u-serious]
    rUSerious --> stop["Stop, and do nothing new"]
    stop --> request[Go back to what you first asked for]
    request --> retrace["Retrace the steps: which served the request, and which were detours"]
    retrace --> simple{Can it explain the problem simply?}
    simple -- no --> admit(["Say that it doesn't understand the problem yet"])
    simple -- yes --> stand["Say where things stand, in plain words"]
    stand --> propose[Propose the simplest fix]
    propose --> wait([Wait for your yes])

    classDef terminal fill:#b2f2bb,stroke:#2f9e44,color:#1b4d2b
    classDef command fill:#ffec99,stroke:#f08c00,color:#7a4a00
    classDef step fill:#a5d8ff,stroke:#1971c2,color:#0b3d6b
    classDef decision fill:#d0bfff,stroke:#6741d9,color:#3b2a80

    class call,admit,wait terminal
    class rUSerious command
    class stop,request,retrace,stand,propose step
    class simple decision
```

1. **Stop.** The agent does nothing new, and goes back to what you first asked for, in your words.
2. **Retrace.** It says which of its steps served that request and which were detours.
3. **Say where things stand,** in plain words, with no jargon, no invented labels and no defence of its earlier choices. If it can't explain the problem simply, it says that it doesn't understand it yet.
4. **Propose the simplest fix,** the boring one, and wait for your yes before it touches anything.

```text
/jfstack:r-u-serious
```
