# How it works

rightfirst is one Python script on three Claude Code hook events, four agents, and a few text files. There is no server and nothing runs in the background.

## The path of a message

```mermaid
flowchart TD
    M[Your message] --> Q{Two questions at once}
    Q -->|How much checking?| L[Level 0-4]
    Q -->|Is a brief worth it?| B[Brief, if the request is new and vague]
    L -->|0| N[Normal Claude Code, nothing added]
    L -->|1| A[Your chat does it and checks it itself]
    L -->|2| A2[Your chat does it] --> K[One checker agent] --> S
    A --> S[Short summary in your chat]
    L -->|3-4| W[worker agent makes the thing]
    B --> W
    W --> T[checker and tester agents]
    T -->|errors| W
    T -->|level 3, with one professional| S
    T -->|level 4| C[council of three: propose, vote, last test]
    C --> S
```

1. **`UserPromptSubmit`** runs before Claude sees your message. Commands (`/…`), very short replies ("ok", "continue") and Claude Code's own notifications are let through at once, with no model call. For the rest, two questions are asked at the same time:
   - *How much checking?* A model gives two labels: how much work it is and what a mistake would cost. If you said how to run the work (quicker, or more carefully), it adds a third, which lowers or raises the level. The code, not the model, turns the labels into a level.
   - *Is a brief worth it?* A quick filter drops the obvious cases, a precise one labels the kind of request, its size and how much you have already described. A brief is written only for something new, of at least medium size, that you left mostly open. If the thing cannot be made without facts only you know, you get up to three questions instead.
   - *Which field is it?* `scripts/fields.py` picks up to two sets of professional rules from `fields/` by the words of the message. No model is called for this. The agents get the paths and check the result against the "Checks" table of each set.
2. **The work.** At levels 1 and 2 your chat does it itself: for a small job, starting an agent costs more than it saves. At levels 3 and 4 it is done by the `worker` agent. It starts with an almost empty context, so each of its steps is cheaper than the same step in a long chat. Your chat passes the request on with a short decision about the look, and reports the result. For a new website, 3D scene or presentation (setting `first_draft_for`) your chat's own model writes the first draft in one go, and the worker checks and finishes it.
3. **`SubagentStop`** runs when an agent finishes. The script records who finished and with what verdict. If the worker tries to finish before its stages are done, it is sent back with the name of the missing stage.
4. **`Stop`** runs when your chat is about to finish. The same rule applies if the chat did the work itself. If the last line is a question to you, or an agent is still working, the chat may stop and the task stays open.

## Levels

| Level | Which messages | Who works | Checks |
|---|---|---|---|
| 0 | talk, questions, one-step actions | your normal chat | none |
| 1 | ordinary work, a mistake is cheap | your chat | its own, no agents |
| 2 | ordinary work with a costly mistake | your chat | one checker |
| 3 | large work | worker (Sonnet) | checker, tester and, if there is something to look at or read, one professional from the council; a retest if errors were found |
| 4 | large work with a costly mistake | worker (Opus) | checker and up to three tests, a council of three that proposes and votes, a last test |

## The agents

- **worker** makes the thing, runs it, starts the checks and fixes what they find.
- **checker** reads: compares the result with your request point by point and checks the facts.
- **tester** tries: runs the script, opens the page at phone and computer size, repeats the original complaint.
- **council** looks at a working result as a user, a professional and a skeptic. A proposal is accepted if two of three vote for it.

The checking agents do not see the worker's reasoning. They get your request, the brief and the result, and a finding without evidence is rejected.

## Safety limits

- A task is sent back to one and the same stage at most twice and at most 8 times in all, then the chat finishes by itself and names what was not checked.
- If the choice of level fails, level 1 is used and you see a short notice. If the brief fails, the work goes on without it.
- A message sent while a task is unfinished reminds the chat what is left. After 12 hours it only mentions the old task.
- If anything in the script fails (no network, a changed format, a bug), your message goes through unchanged and you see one line saying so.
- Level 4 is picked automatically at most 3 times a day by default; after that level 3 is used.
- Scripted `claude -p` runs are left alone.

## Files

| Path | What it is |
|---|---|
| `scripts/rightfirst.py` | the hook: commands, levels, order of stages |
| `scripts/intake.py` | model calls, brief, facts about the project |
| `scripts/fields.py` | picks the field rules by the words of a message |
| `scripts/screenshot.sh`, `.mjs` | page screenshots for the agents |
| `prompts/level.md` | how the level is chosen |
| `prompts/intake-quick.md`, `intake.md`, `brief.md` | whether a brief is needed, and the brief |
| `prompts/orders.md` | what your chat is told to do |
| `prompts/stages.md` | the checks of each level (the same text is inside `agents/worker.md`) |
| `agents/` | the four agents |
| `fields/*.md`, `fields.json` | rules for 13 fields, and which words choose them |
| `fields/measure.mjs` | measures a page: contrast, sideways scroll, press targets, LCP, CLS |
| `fields/new-field.md`, `SOURCES.md` | how to add a field; where the rules come from |
| `tests/logic.py` | free test of the code, no model calls |
| `tests/fields.py` | free test of the field choice on 144 messages, and of the rule files |
| `tests/levels.py` | paid test of the level and brief choice, about $0.10 |

## Changing it

Fork the repository and edit the text files: the prompts are plain Markdown. If you change `prompts/stages.md`, make the same change in `agents/worker.md`; `python3 tests/logic.py` checks that they match. To try your copy without installing it:

```
claude --plugin-dir /path/to/your/rightfirst
```
