# Moving from another project

For people who already work with one of the well-known plugins or skill sets and do not want to lose what they use there. The tables name the function there and what replaces it here. What taskoutfit does not have is written under each table: keep the other project for it, or do without it.

## In Claude Code

1. Install taskoutfit and write **"switch from superpowers to taskoutfit"** (or the name of your plugin, or `taskoutfit switch`). Claude looks at what is installed, says what replaces what and what is missing, and asks.
2. After your yes the other plugin is switched off with the usual command of Claude Code. Nothing is deleted: its files and settings stay.
3. **"switch my old plugins back on"** returns everything that was switched off.

Without Claude, in a copy of this repository: `python3 scripts/switching.py look`, `off <plugin>`, `back`.

Two plugins that both give working rules or both return unfinished work get in each other's way and are paid for twice, so do not run them side by side for long. Plugins with another purpose (a language server, a connector, a theme) stay as they are.

## In other programs

Switch the other extension off with the command of the program itself, then install taskoutfit as described in [PLUGINS.md](PLUGINS.md). Rules you wrote yourself in AGENTS.md, GEMINI.md, `.cursor/rules` and similar files stay in place and take precedence.

## What replaces what

Compared on 2026-12-23 by the descriptions and files of the projects. The right column says where to find the function, not that both do it equally well: no side-by-side measurements were made.

### [superpowers](https://github.com/obra/superpowers)

| There | Here |
|---|---|
| brainstorming, a design before the code | by itself for a short request for something new; or `taskoutfit 3: <task>` |
| writing and executing plans | `make a plan for …`, the skill plan; the plan continues in later chats |
| test-driven development | `write the test first: …`, the method Test first |
| systematic debugging | by itself for an error in code |
| code review, verification before completion | `review my changes`; the check before completion is always on |

Not in taskoutfit: separate working copies (git worktrees) for every task; Claude Code has them itself: `claude --worktree`.

### [gstack](https://github.com/garrytan/gstack)

| There | Here |
|---|---|
| /careful, the guard of destructive commands | always on; `taskoutfit off guard` switches it off |
| /freeze, /unfreeze | `taskoutfit only <folder>`, `taskoutfit only off` |
| /review, /qa, /ship | `review my changes`, `test this as a user`, `prepare the release` |
| /office-hours, plan reviews | `make a plan for …`, then `taskoutfit 4: review this plan` |

Not in taskoutfit: its own browser, deployment to servers and design generation.

### [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)

| There | Here |
|---|---|
| autopilot, ralph: work until it is verified | `taskoutfit 3: <task>` or `taskoutfit 4: <task>` |
| deep-interview | questions are asked by themselves when a task cannot be done without the answer |
| model routing | always on; `taskoutfit off model` switches it off |
| ultrawork, teams | level 3 and 4 give the work to separate agents |

Not in taskoutfit: teams of many parallel agents and questions to Codex or Gemini from inside Claude Code.

### [ecc](https://github.com/affaan-m/ECC)

| There | Here |
|---|---|
| /plan, /code-review, /tdd | `make a plan for …`, `review my changes`, `write the test first: …` |
| rules for languages and roles | the card of the profession comes with the request |
| instincts, learning | `remember: <rule>`; corrections apply in later chats and other programs |
| session save and resume | `continue the last chat` |

Not in taskoutfit: its large collection of narrow skills; a separate skill can stay installed next to taskoutfit.

### [claude-mem](https://github.com/thedotmack/claude-mem)

| There | Here |
|---|---|
| context of the previous session | one line at the start of a chat; `continue the last chat` for its last request and the end of the answer |
| saved preferences | `remember: <rule>` |

Not in taskoutfit: a searchable history of all chats. If you use the search, keep claude-mem: the two do not get in each other's way.

### [ponytail](https://github.com/DietrichGebert/ponytail)

| There | Here |
|---|---|
| the simplest solution | part of the standard for code; `simplify this code` for what exists |
| /ponytail-review, /ponytail-audit | `review my changes`, `audit this project` |
| the cost of the work | `taskoutfit usage` |

Not in taskoutfit: the band with the cost above the prompt.

### [caveman](https://github.com/JuliusBrussee/caveman)

| There | Here |
|---|---|
| short answers | part of the working rules; stronger with the pace `economical` |
| shorter output of commands | always on for tests, builds and installers |
| choice of the model | always on; `taskoutfit off model` switches it off |

Not in taskoutfit: compression of files, web pages and diffs, answers in fragments.

### [humanizer](https://github.com/blader/humanizer)

| There | Here |
|---|---|
| removing the signs of machine text | by itself for texts, the standard for texts |

### [impeccable](https://github.com/pbakaus/impeccable)

| There | Here |
|---|---|
| design rules for pages | by itself for websites and apps, with measuring in the browser |
| critique, audit, polish | `review the design of this page`, `check accessibility` |

Not in taskoutfit: changing a page live in the browser; it can stay installed next to taskoutfit.

### [agent-skills](https://github.com/addyosmani/agent-skills)

| There | Here |
|---|---|
| /spec, /plan, /build | `write a specification for …`, `make a plan for …` |
| /test, /review, /code-simplify | `write the test first: …`, `review my changes`, `simplify this code` |
| /ship | `prepare the release` |

### [compound-engineering](https://github.com/EveryInc/compound-engineering-plugin)

| There | Here |
|---|---|
| plan, work, review | `make a plan for …`, then the work; the check is always on |
| compound: keeping what was learned | `remember: <rule>`, or a correction in ordinary words |

Not in taskoutfit: its set of narrow reviewers, each a separate agent.

### [planning-with-files](https://github.com/OthmanAdi/planning-with-files)

| There | Here |
|---|---|
| the plan, findings and progress in files | `make a plan for …`: PLAN.md in the project |
| going on after a break | `continue the last chat` |
