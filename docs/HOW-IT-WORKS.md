# How it works

taskoutfit consists of Python scripts attached to six Claude Code hook events, four agents, five skills and text files with rules. It has no server and no background service.

## The start of a chat

**`SessionStart`** gives Claude the standing rules from `prompts/rules.md`, your answers from the setup and your saved corrections: 3,000 to 5,000 characters as a rule, 9,500 at most. Corrections on one topic, such as design, are only named, and read when a task is about it. On the very first message it also asks Claude to run the setup, once.

The setup (`skills/setup`, `scripts/setup.py`) reads the language, your rules, hooks, skills, plugins and the names of connectors, never their keys. Where an existing tool performs the function of a component, that component is switched off. Everything it writes goes into its own folder, `taskoutfit` inside your Claude settings folder.

## The path of a message

```mermaid
flowchart TD
    M[Your message] --> Q{What does it need?}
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

1. **`UserPromptSubmit`** runs before Claude sees your message. Commands (`/…`), very short replies ("ok", "continue") and Claude Code's own notifications are let through at once, with no model call. For the rest, everything below is decided without your part; there is no mode to switch:
   - *How much checking?* A model gives two labels: how much work it is and what a mistake would cost. If you said how to run the work (quicker, or more carefully), it adds a third, which lowers or raises the level. The code, not the model, turns the labels into a level. If you say that a result just handed over is wrong, this counts as a costly mistake, so the correction gets rules and a check even when the first attempt was an ordinary task.
   - *Anything at all?* Questions and ordinary tasks (levels 0 and 1) go to your chat without additions; the start of the chat brings one short instruction to work in few steps.  The general rules of work arrive together with the first task of level 2 or higher, not at the start of the chat.
   - *Which model answers?* The script writes down what the request needs, and `hooks/model.js` picks the model: [table](#which-model-answers).
   - *Is a brief worth it?* A quick filter drops the obvious cases, a precise one labels the kind of request, its size and how much you have already described. A brief is written only for something new, of at least medium size, that you left mostly open. If the thing cannot be made without facts only you know, you get up to three questions instead.
   - *Which field is it?* `scripts/fields.py` selects up to two sets of professional rules from the 13 standards and 142 profession cards in `fields/` by the wording of the message. If the wording identifies no profession, the model that sets the level also receives the list of names and may choose one card, within the same call. The agents check the result against the "Checks" table of each set.
   - *How does the profession work?* Each profession has three working methods in `fields/methods/`: the order of steps for its typical tasks, what to ask first, and what a finished result contains. The card and the one method that fits the request are inserted as text, without the list of sources: about 1,200 characters, 1,480 at most. No file has to be opened for them. The other two methods are only named, with the path. Outside a request that needs them, cards and methods take no space in the chat.
   - *Is a tool missing?* `scripts/tools.py` compares the words with the checked list, `tools/catalogue.json`, also without a model. If the message plainly needs something you do not have, Claude gets one entry from the list and mentions it in one line. Each tool is offered once.
2. **The work.** At levels 1 and 2 your chat does it itself: for a small job, starting an agent costs more than it saves. At levels 3 and 4 it is done by the `worker` agent. It starts with an almost empty context, so each of its steps is cheaper than the same step in a long chat. Your chat passes the request on with a short decision about the look, and reports the result. For a new website, 3D scene or presentation (setting `first_draft_for`) your chat's own model writes the first draft in one go, and the worker checks and finishes it.
3. **`SubagentStop`** runs when an agent finishes. The script records who finished and with what verdict. If the worker tries to finish before its stages are done, it is sent back with the name of the missing stage.
4. **`Stop`** runs when your chat is about to finish. The same rule applies if the chat did the work itself. If the last line is a question to you, or an agent is still working, the chat may stop and the task stays open.

## Levels

| Level | Which messages | Who works | Checks |
|---|---|---|---|
| 0 | talk, questions, one-step actions | your normal chat | none |
| 1 | ordinary work, a mistake is cheap | your chat, without additions | its own, no agents |
| 2 | ordinary work with a costly mistake | your chat | one checker |
| 3 | large work | worker (Sonnet) | checker, tester and, if there is something to look at or read, one professional from the council; a retest if errors were found |
| 4 | large work with a costly mistake | worker (Opus; Fable in a chat on Fable) | checker and up to three tests, a council of three that proposes and votes, a last test |

## Which model answers

This section is about Claude Code; for the other programs see [What works where](PLUGINS.md#what-works-where).

The model selected for the chat is the upper limit: a request can go to a less expensive model, never to a more capable one.

| Request | Chat on Fable | Chat on Opus | Chat on Sonnet | Chat on Haiku |
|---|---|---|---|---|
| a simple question before the first piece of work | Sonnet | Sonnet | Haiku | Haiku |
| an ordinary task (levels 0 and 1) | Sonnet | Sonnet | Sonnet | Haiku |
| an important one: levels 2 and 3, a costly mistake, a failed choice of level | Opus | Opus | Sonnet | Haiku |
| the most demanding: level 4 or a request to be more careful | Fable | Opus | Sonnet | Haiku |

- **Simple question.** One that belongs to no professional field: a question about medicine, law, taxes or code goes to Sonnet.
- **Up at once, down after a pause.** Another model has to read the whole chat again. After an important request the chat therefore stays on the more capable model and comes down only after a pause of an hour, when the chat would be read again in any case.
- **Your choice.** If you change to a more capable model with `/model` during a chat, taskoutfit leaves that chat alone. `/model` shows the model you selected; the status line names the other one while it answers.
- **No answer.** If the other model is not available to you or does not answer, the model of the chat does, and the chat is left alone from then on.
- **Fable and usage credits.** On some plans Fable is paid for with usage credits. Requests that go to Sonnet or Opus do not call Fable.
- **Agents** have models of their own: the settings `worker_model` and `full_worker_model`.
- **Less or more.** If you asked to spend less, only a costly mistake counts as important, and the row for the most demanding requests is not used. With the wish for more checking the choice is off. `taskoutfit off model` switches it off as well.
- **Requirement.** Claude Code 2.1.309 or later with modules of plugins allowed; otherwise your model answers as before.

## The agents

- **worker** makes the thing, runs it, starts the checks and fixes what they find.
- **checker** reads: compares the result with your request point by point and checks the facts.
- **tester** tries: runs the script, opens the page at phone and computer size, repeats the original complaint.
- **council** looks at a working result as a user, a professional and a skeptic. A proposal is accepted if two of three vote for it.

The checking agents do not see the worker's reasoning. They get your request, the brief and the result, and a finding without evidence is rejected.

## Safety limits

- A task is sent back to one and the same stage at most twice and at most 8 times in all, then the chat finishes by itself and names what was not checked.
- If the choice of level fails, the chat does the work with the professional rules and without agents, and you see a short notice. If the brief fails, the work goes on without it.
- A message sent while a task is unfinished reminds the chat what is left. After 12 hours it only mentions the old task.
- If anything in the script fails (no network, a changed format, a bug), your message goes through unchanged and you see one line saying so.
- Level 4 is picked automatically at most 3 times a day by default; after that level 3 is used.
- Scripted `claude -p` runs are left alone.

## Commands and their output

`scripts/guard.py` runs before and after the tools that run commands and change files, without a model.

- **Held commands.** Recursive deletion of folders with work in them, discarding uncommitted changes, rewriting the history of a remote branch, dropping databases and tables, deletion in clusters and clouds, erasing disks. Claude Code then asks you, and the question says what the command would do. Deletion of what a build creates again (`node_modules`, `dist`, caches) and of temporary folders passes. The guard reads the text of the command: it reduces accidents and does not replace permissions or a sandbox. A script that deletes from inside is not recognised.
- **One folder.** After `taskoutfit only <folder>` the tools that change files are refused outside it, until `taskoutfit only off`. Commands in the shell are not covered.
- **Long output.** For tests, builds, linters and installers, lines about passed tests and progress are removed. Errors, failures and the summary stay. The full text is stored in the temporary folder and its path is added. Output of other commands is never touched.

## Continuing the last chat

When a chat finishes an answer, `scripts/resume.py` stores the last request and the end of the answer for this folder, at most three chats, for 30 days. A new chat in the folder gets one line saying that such a note exists; `continue the last chat` brings the note itself. No model is called and no other history is kept. `taskoutfit off continuation` stops the notes.

## Improving existing settings

`skills/improve` and `scripts/improve.py` review the user's own `CLAUDE.md`, rules, skills, agents and settings. The script reports signs (length, missing basic rules, vague wording, unclear skill descriptions); the assistant reads the files, selects at most five changes and prepares them. Each is shown as a difference with a code and applied only with that code after approval. Earlier versions are kept and can be restored. The complete list of limits is in [SECURITY.md](../SECURITY.md#changes-to-existing-files).

## Settings

Open `/plugin` → taskoutfit → configure, or pass one at install time, for example `--config mode=manual`. A value set here wins over the answer about cost from the setup.

| Setting | Default | What it changes |
|---|---|---|
| `mode` | `auto` | `manual`: runs only on messages that start with `taskoutfit:` |
| `brief` | on | expand short requests into a full brief |
| `max_level` | 4 | the highest level it may pick by itself; 2 if you chose "lower usage" |
| `full_per_day` | 3 | how many times a day it may pick level 4 by itself; 0 for "lower usage", 6 for "quality" |
| `worker_model` | `sonnet` | who does the work at level 3 |
| `full_worker_model` | `opus` | who does the work at level 4 |
| `field_rules` | on | give the agents professional rules for the field of the task |
| `first_draft_for` | `websites, 3d, presentations` | fields where your chat's own model writes the first draft; `none` switches this off |
| `rules_file` | none | a text file with your own preferences |
| `projects_dir` | none | your projects folder, so that a request can name a project |
| `parts_off` | none | parts switched off for everyone, for a company's settings file |

## Commands

Ordinary messages that the plugin handles itself, without a model.

| Command | What it does |
|---|---|
| `taskoutfit: <task>` | run on this task even if it would have been skipped |
| `taskoutfit 3: <task>` | choose the level yourself, 0 to 4 |
| `taskoutfit off` / `on` | this chat |
| `taskoutfit off everywhere` / `on everywhere` | all chats |
| `remember: <rule>` | save a rule for all later chats |
| `continue the last chat` | go on where the previous chat in this folder stopped |
| `taskoutfit only <folder>` / `only off` | change files in this folder only |
| `taskoutfit usage`, `taskoutfit usage 30` | use of the last 7 or 30 days by model and project, from the records Claude Code keeps on this computer |
| `taskoutfit switch` | compare with the plugins you have and [move](SWITCHING.md) |
| `stop` | drop the checks of the current task |
| `taskoutfit off memory` / `on memory` | one part, by its plain name: checks, briefs, professional rules, working rules, corrections, my skills, tool offers, planner, prompt writer, strict check, model choice, guard, short output, continuation, backups |
| `taskoutfit status` | check the setup, see how many tasks ran |

In a terminal, from the plugin's folder: `python3 scripts/setup.py` shows its own commands, among them `export <folder>` (skills for other agents), `rules` (the working rules as text for another agent's rules file), `connect` and `disconnect` (other AI programs), `chat <folder>` (rules and skills for a chat on a website), `team <folder>`, `backup` and `remove`.

## In other AI programs

The native plugins are described in [Plugins for other programs](PLUGINS.md). The installer is the other way, text only: `scripts/connect.py` puts two things where the program looks for them: one marked block in its rules file, and five skills in `~/.agents/skills`.

| Program | Rules go to | Seen in the program |
|---|---|---|
| GitHub Copilot CLI | `~/.copilot/copilot-instructions.md` | yes: it lists the rules and all five skills |
| Codex | `~/.codex/AGENTS.md`, or `AGENTS.override.md` if you use it | no, by its documentation |
| Gemini CLI | `~/.gemini/GEMINI.md` | no, by its documentation |
| OpenCode | `~/.config/opencode/AGENTS.md` | no, by its documentation |
| Cursor | you paste them once in Settings, Rules | no, by its documentation |

The block holds the working rules, what to do with a short request, and your saved corrections. All files are checked before the first is changed, the original is copied, and a file you edited inside our block is not overwritten. There is no program that enforces the checks there, as there is in Claude Code: the AI follows them as rules.

For a chat on a website, `setup.py chat <folder>` makes short rules to paste and skills to upload.

## For a team

See [For a team or a company](TEAMS.md).

## Files

| Path | What it is |
|---|---|
| `scripts/taskoutfit.py` | the hook: commands, levels, order of stages |
| `hooks/model.js` | applies the choice of the model to each request of the chat |
| `scripts/guard.py`, `commands.py` | held commands, one folder, shorter output |
| `scripts/resume.py`, `usage.py` | notes of the last chat; the report on use |
| `scripts/switching.py` | moving from another plugin and back; makes [SWITCHING.md](SWITCHING.md) |
| `scripts/intake.py` | model calls, brief, facts about the project |
| `scripts/home.py`, `setup.py` | parts, answers, corrections, list of skills, copies; setup, export, removal |
| `install.py` | setup in a terminal, for people without Claude Code or with several programs |
| `scripts/connect.py` | other AI programs: rules files, common skills, taking them out |
| `scripts/team.py` | settings files for a team |
| `scripts/tools.py`, `tools/catalogue.json` | the checked list of skills and connectors |
| `tools/packs.json` | open skill sets by profession, with the space each takes in every chat |
| `skills/` | setup, improve, plan, prompt, full-check |
| `scripts/improve.py` | approved, reversible changes to the user's own instructions |
| `prompts/rules.md` | the standing rules |
| `scripts/fields.py` | picks the field rules by the words of a message |
| `scripts/screenshot.sh`, `.mjs` | page screenshots for the agents |
| `prompts/level.md` | how the level is chosen |
| `prompts/intake-quick.md`, `intake.md`, `brief.md` | whether a brief is needed, and the brief |
| `prompts/orders.md` | what your chat is told to do |
| `prompts/stages.md` | the checks of each level (the same text is inside `agents/worker.md`) |
| `agents/` | the four agents |
| `fields/*.md`, `fields.json` | 13 detailed standards, and the wording that selects them |
| `fields/professions/*.md`, `professions.json` | 142 profession and task cards, and the wording that selects them |
| `fields/methods/*.md` | 426 working methods, three for each profession, and the word stems that select them |
| `fields/measure.mjs` | measures a page: contrast, sideways scroll, press targets, LCP, CLS |
| `fields/new-field.md`, `SOURCES.md` | how to add a field; where the rules come from |
| `tests/logic.py` | free test of the code, no model calls |
| `tests/setup.py` | free test of the setup, parts, copies, offers, export and removal |
| `tests/connect.py` | free test of other programs, the installer and team files |
| `tests/fields.py` | free test of the field choice on 144 messages, and of the rule files |
| `tests/professions.py` | free test of the 142 cards: structure, sources, and the choice of card and method on 427 messages |
| `tests/commands.py`, `moving.py` | free test of the guard, shorter output, continuation, usage and moving |
| `tests/plugins.py` | free test of the plugins for other programs with their documented events |
| `tests/languages.py` | free test of the page in other languages: complete, up to date, same figures, working links |
| `tests/improve.py` | free test of changes to existing files: approval, refusal, return |
| `assets/` | pictures for this page and their source |
| `tests/levels.py` | paid test of the level and brief choice, about $0.10 |

## Changing it

To adapt taskoutfit, fork the repository and edit the text files; the prompts are plain Markdown. If you change `prompts/stages.md`, make the same change in `agents/worker.md`; `python3 tests/logic.py` checks that they match. To try your copy without installing it:

```
claude --plugin-dir /path/to/your/taskoutfit
```
