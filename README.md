# taskoutfit

<p align="center"><img src="assets/cover-en.png" alt="taskoutfit: a tool board where the tools the task needs are taken and the rest stay as outlines" width="100%"></p>

**A free add-on for Claude Code.** You install it with one line and answer up to three simple questions. After that you write as usual: taskoutfit works out how much care each request needs and brings what fits it, from professional rules to independent checks.

[Русская версия](README.ru.md) · [How it works](docs/HOW-IT-WORKS.md) · [Measurements](docs/MEASUREMENTS.md) · [What we studied](docs/RESEARCH.md)

## What you get

- **Claude set up for you.** It looks at your language, skills and rules, asks what you do and whether price or quality matters more, and switches on what suits you. What you already have stays yours.
- **A short request is enough.** For something new and big it first writes a full brief: who it is for, what must be in it, how to tell that it is done.
- **Professional rules for 13 fields:** websites, 3D, apps, code, business, marketing, presentations, data, texts, contracts, research, games, careers.
- **Checks that are not skipped.** A big job goes to separate agents that did not make it. A program, not a promise, keeps it from finishing before they have looked.
- **The right tool for the task.** If a job needs a skill or connector you do not have (Google Workspace, Notion, Figma, PowerPoint files and so on), it offers one from a checked list of 30 and says who makes it and what access it gets. Nothing is installed without your yes.
- **It remembers corrections.** Tell it once that prices should be in euros, and the next chat knows.

<p align="center"><img src="assets/tasks-en.png" alt="Three requests. A question about TCP and UDP: nothing extra. A script that sorts downloads: field rules and a check. A PowerPoint presentation: brief, field rules, worker, checks and an offered skill. Your own rules are always on." width="100%"></p>

## Is it for you?

| Yes, if you | No, if you |
|---|---|
| use Claude Code and do not want to assemble skills and settings yourself | want to spend less: it does **not** reliably save money or limits |
| make sites, documents, programs or reports and need them right | need the fastest answer: checked jobs usually take longer |
| write short requests and expect Claude to fill in the rest | already have a system of your own that decides how every task is done |
| | use only the claude.ai website: there you can take the [skills](#other-ai-tools), but not the automatic part |

## Install

You need [Claude Code](https://code.claude.com/docs) 2.1.292 or newer (terminal or desktop app) and Python 3.9 or newer.

**Easiest way.** Paste this into Claude Code:

```
Install the taskoutfit plugin: run `claude plugin install taskoutfit --marketplace rettargatted/taskoutfit` in the shell and tell me when it is done.
```

**Or run it yourself** in a terminal:

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

Then **start a new chat and write anything.** The first setup begins by itself. If you do not feel like answering, say "decide yourself".

Claude Code does not let a plugin sign you in, so one step may be left for you: if the setup says so, run `claude auth login` in a terminal once. To check everything for free, send `taskoutfit status`.

## Use

Just write. There are no commands to learn.

| You write | What happens |
|---|---|
| `what's the difference between TCP and UDP?` | nothing extra, Claude answers |
| `write a script that sorts my downloads by type` | your chat does it and runs it before answering |
| `still broken, second time already` | your chat fixes it, then a separate agent checks |
| `make me a habit tracker page` | a brief, a worker, a checker, a tester and a professional |
| `an online shop for a client, with payments` | a stronger worker, all checks and a council that votes |

In your own words you can also say:

- "throw together a quick draft" or "this matters, check everything": less or more care;
- "remember: no serif fonts": a lasting rule;
- "write me a prompt for Midjourney": a ready prompt for another AI;
- "full check": the strictest check, for health, money, law and deletion;
- "stop": drop the checks of this task.

At the end you get one short message: what is ready and where, what was decided for you, what was checked and what was not.

## The parts

Each can be switched off separately: say "taskoutfit setup" and which one.

| Part | What it does |
|---|---|
| `pipeline` | picks the level of care for every message and does not let checks be skipped |
| `brief` | turns a short request into a full brief |
| `fields` | rules with checks and sources for 13 fields; [add your own](fields/new-field.md) |
| `tools` | offers a checked skill or connector when a task needs one |
| `rules` | short working rules at the start of every chat |
| `memory` | keeps your corrections |
| `skills` | knows which skills you have and names the right one in the brief |
| `plan` | leads a big job through several chats |
| `prompt` | writes prompts for other AI tools: text, code, pictures, video, voice |
| `full_check` | a strict check when a mistake is dangerous |
| `backup` | a weekly copy of your Claude settings on your own computer |

Finer settings (when to run, which models work, how many expensive checks a day) are in `/plugin` → taskoutfit → configure. To spend less, choose "spend less" in the setup, or set `mode` to `manual`: then it runs only when a message starts with `taskoutfit:`. All of them are listed in [How it works](docs/HOW-IT-WORKS.md#settings).

## Other AI tools

**Skills** use an open format, and the documentation of Codex, Cursor, Grok Build, Gemini CLI and GitHub Copilot names one common folder for them. To copy ours there, say in Claude Code: "export the taskoutfit skills for other agents". You get the prompt writer, the planner, the full check and the professional rules. This was checked against the format, not inside those programs.

**Prompts.** When another AI does the job better, such as pictures, video or voice, it prepares a prompt you can paste there.

**Connectors** are made and run by their services. You sign in on the service's own page; taskoutfit neither asks for nor stores your passwords.

The automatic part, meaning levels, briefs and compulsory checks, works only in Claude Code.

## Cost

taskoutfit is free. The work it adds uses your Claude plan or API balance.

- In nine measured tasks three came out cheaper than plain Claude Code and six dearer, from 47% less to 148% more. Eight of the nine took longer. **Do not count on savings.**
- What it buys: a blind judge compared seven of them and preferred the result made with the pipeline in six. The judge was a model, not a person.
- Its rules and descriptions add roughly 1,500 tokens to each chat, and choosing the level costs about half a cent per message.

Each task was run once, on the earlier private version with Russian prompts. [All figures and caveats](docs/MEASUREMENTS.md).

## What has not been tested

- **This version on live tasks.** Its free tests pass, and so did installing it, setting it up and removing it in an empty profile and in one with somebody's own settings. Whole jobs with the English prompts have not been run.
- The first setup as a live conversation: its commands were tested, the talk itself was not.
- Eleven of the thirteen sets of field rules on real work: only websites and 3D were tried.
- Linux on a real task, and Windows, where it should work through WSL.
- The skills and connectors from the list: their pages, licences and access were read, the programs were not run.

Found something wrong? [Open an issue](https://github.com/rettargatted/taskoutfit/issues).

## Privacy and safety

- No server and no statistics of its own. Everything goes through your own Claude account.
- To choose the level and write a brief, a model gets your message, the end of the last reply and, for a brief, file names in the current folder, the start of its `CLAUDE.md` and `README.md`, the names of your skills and your saved rules. What looks like a key or password is masked, but a mask can miss something.
- Your answers, corrections and copies lie in the folder `taskoutfit` inside your Claude settings folder, usually `~/.claude/taskoutfit`. Copies of settings may contain keys if you keep keys there, so only your user can open them, and they are never sent anywhere.
- It does not edit your `CLAUDE.md`, settings, skills or connectors. Agents are told not to send, publish, pay or permanently delete anything, and Claude Code's own permission prompts keep working.
- A plugin runs code on your computer. Ours is about 1,300 lines of Python in [scripts/](scripts); look before you install, here and anywhere.

## Remove

Say "remove taskoutfit completely", or do it by hand. To pause it instead, send `taskoutfit off everywhere`.

1. Your answers, corrections and copies stay until you delete the folder `~/.claude/taskoutfit`. Keep it if you may come back.
2. The plugin itself:

```bash
claude plugin uninstall taskoutfit@taskoutfit
```

```bash
claude plugin marketplace remove taskoutfit
```

Your own settings are as they were. Tools you agreed to install stay: they are separate, remove them in `/plugin`.

## If something is wrong

| What you see | What to do |
|---|---|
| "Not logged in" | run `claude auth login` in a terminal once: the command has its own sign-in, separate from the desktop app |
| "claude command: not found" | set the environment variable `TASKOUTFIT_CLAUDE` to its full path |
| the look of a page "was not checked" | install Node 22 or newer and Chrome, Edge or Brave; the plugin works without them |
| it does too much for small things | say "taskoutfit setup, spend less", or send `taskoutfit off` for this chat |
| the wrong level | start the message with `taskoutfit 1:`, a number from 0 to 4 |

## Similar projects and thanks

[superpowers](https://github.com/obra/superpowers) is a full development method, [spec-kit](https://github.com/github/spec-kit) starts from a specification, [wshobson/agents](https://github.com/wshobson/agents) is a large collection of agents. If one of them suits you better, take it. What we learned from these and other projects, with authors and licences, is in [What we studied](docs/RESEARCH.md) and [Sources of the field rules](fields/SOURCES.md).

[MIT licence](LICENSE). An independent project, not affiliated with Anthropic or the services it names. The letters in the pictures are Sofia Sans (SIL OFL 1.1).
