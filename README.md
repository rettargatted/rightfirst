# rightfirst

**A Claude Code plugin that aims to get the result right the first time.** You write one short line. rightfirst works out how much care the job needs. Small talk and one-step requests pass straight through, ordinary jobs stay in your chat, and big ones get a full brief, a separate worker and independent checks that a program does not let it skip.

[Русская версия](README.ru.md) · [How it works](docs/HOW-IT-WORKS.md) · [Measurements](docs/MEASUREMENTS.md) · [Sources of the rules](fields/SOURCES.md)

> **What it does not do:** it does not reliably save money. In nine measured tasks three came out cheaper than plain Claude Code and six more expensive, from 47% less to 148% more, and eight of the nine were slower. You pay for a brief and independent checks. See [Cost](#cost).
>
> **State:** the figures come from the private version with Russian prompts that this plugin was made from. This English version has passed its free tests but has not yet been run on live tasks. See [What has not been tested](#what-has-not-been-tested).

## Install

You need [Claude Code](https://code.claude.com/docs) 2.1.292 or newer and Python 3.9 or newer (`python3`). Tested on macOS only. It should also work on Linux, and on Windows through WSL.

**Easiest way.** Paste this into Claude Code, in the terminal or in the desktop app:

```
Install the rightfirst plugin: run `claude plugin install rightfirst --marketplace rettargatted/rightfirst` in the shell and tell me when it is done.
```

**Or run it yourself** in a terminal:

```bash
claude plugin install rightfirst --marketplace rettargatted/rightfirst
```

Then start a new session and send:

```
rightfirst status
```

You should see ticks next to Python, the `claude` command and its sign-in. This check is free. That is the whole setup.

## Use

Just write as usual. In a new chat:

| You write | What happens |
|---|---|
| `what's the difference between TCP and UDP?` | nothing is added, Claude answers |
| `rename this folder to archive` | nothing is added |
| `write a script that sorts my downloads by type` | level 1: your chat does it and runs it before answering |
| `still broken, second time already` | level 2: your chat fixes it, then a separate agent checks |
| `make me a habit tracker page` | a full brief first, then level 3: a worker, a checker, a tester and a professional |
| `an online shop for a client, with payments` | level 4: a stronger worker, all checks and a council that votes |

At the end you get one short message: what is ready and where, what was decided for you, what was checked and what was not.

### You do not need commands

Say it in your own words, and it adjusts:

- "throw together a quick draft" or "enough checking, give me what you have" lowers the level or ends the task at hand;
- "this matters, check everything" raises it, also for something already made;
- "continue", or any other message while a task is unfinished, brings the chat back to where it stopped. A task older than 12 hours is not pushed on;
- if an agent does not start, the chat is sent back to that stage at most twice, then finishes by itself and says what was not checked.

You are asked only for a fact without which the wrong thing would be made, and before sending, spending money or deleting for good.

### Commands, if you want them

Type them as ordinary messages. They are handled by the plugin and cost nothing.

| Command | What it does |
|---|---|
| `rightfirst: <task>` | run on this task even if it would have been skipped |
| `rightfirst 3: <task>` | choose the level yourself, 0 to 4 |
| `rightfirst off` / `rightfirst on`, also `turn off rightfirst` | this chat |
| `rightfirst off everywhere` / `rightfirst on everywhere` | all chats |
| `stop` | drop the checks of the current task |
| `rightfirst status` | check the setup, see how many tasks ran |

## Make it yours

Open `/config` in Claude Code, or `/plugin` → rightfirst → configure. You can also pass a setting at install time with `--config`, for example `--config mode=manual`.

| Setting | Default | What it changes |
|---|---|---|
| `mode` | `auto` | `manual`: runs only on messages that start with `rightfirst:` |
| `brief` | on | expand short requests into a full brief |
| `max_level` | 4 | the highest level it may pick by itself |
| `full_per_day` | 3 | how many times a day it may pick level 4 by itself |
| `worker_model` | `sonnet` | who does the work at level 3 |
| `full_worker_model` | `opus` | who does the work at level 4 |
| `field_rules` | on | give the agents professional rules for the field of the task |
| `first_draft_for` | `websites, 3d, presentations` | fields where your chat's own model writes the first draft; `none` switches this off |
| `rules_file` | none | a text file with your own preferences |
| `projects_dir` | none | your projects folder, so that a request can name a project |

The rules file is plain text, for example:

```
Answer in Spanish.
Save documents in ~/Documents/claude.
Pages: dark theme, no emoji.
```

**To spend less:** `mode=manual` (you decide when a check is worth it), `max_level=2` (no worker, no council, at most one checker), `brief=false`.

### Rules by field

The `fields/` folder holds short professional rules with checks and sources for 13 fields: websites, 3D on the web, apps, code, business, marketing, presentations, data, texts, contracts, research, games and careers. They are picked by the words of your message (English and Russian), without calling a model, two sets at most. To add your own field, follow [new-field.md](fields/new-field.md).

The rules are retold in our own words from public standards and open projects, listed in [SOURCES.md](fields/SOURCES.md). The contracts set does not replace a lawyer.

## Cost

**One run per task**, API prices, 22 December 2026, measured on the private version with Russian prompts. On a subscription this is usage, not a charge. "Plain" is Claude Code with Opus and no plugin.

| Task | Level | Plain | With rightfirst | Cost |
|---|---|---|---|---|
| Coffee shop website | 3 | $1.33, 439 s | $1.50, 537 s | +13% |
| Pomodoro timer page | 3 | $0.82, 193 s | $0.79, 313 s | -4% |
| Presentation, 6 slides | 4 | $1.21, 178 s | $3.00, 775 s | +148% |
| Offer letter to a client | 1 | $0.24, 14 s | $0.25, 17 s | +4% |
| Letter to parents | 1 | $0.44, 15 s | $0.25, 17 s | -43% |
| Research with sources | 2 | $1.88, 216 s | $0.99, 153 s | -47% |
| Report from a sales table | 2 | $0.49, 54 s | $0.77, 119 s | +57% |
| Fixing someone else's code | 2 | $0.39, 49 s | $0.45, 78 s | +15% |
| Photo-sorting script | 2 | $0.34, 39 s | $0.84, 148 s | +147% |

- **Do not count on savings.** How much two runs of one task differ was not measured, so small differences mean nothing.
- **It is usually slower,** up to four times at the highest level.
- **What the money buys:** a blind judge compared seven tasks and preferred the result made with rightfirst in six; research was a draw. In the code task both fixes passed all hidden checks. The plain photo script pulled pictures out of document packages and split paired photos; the one made with rightfirst did not. The judge was a model, not a person.
- **Passing messages through is cheap, not free:** deciding about a message costs about half a cent and under a second. Messages of a word or two are not sent anywhere.

Details and caveats: [Measurements](docs/MEASUREMENTS.md).

## What has not been tested

- This English version on live tasks: neither whole jobs, nor its choice of level, nor how well the model recognises "quicker" and "more careful" in your words. Only the free tests in `tests/` and installation were run.
- Eleven of the thirteen field sets on real work: only websites and 3D were tried.
- Level 4 on anything but a presentation, Linux and Windows on a real task, and whether people, not a model, prefer the results.

## Privacy and safety

- There is no server and no telemetry of its own. Everything goes through your own Claude Code and your own account.
- To decide about a message, the plugin sends it to a model together with the end of Claude's last reply. For a brief it adds file names in the current folder, the start of its `CLAUDE.md` and `README.md`, and your rules file. Things that look like keys and passwords in those files are masked, but a mask can miss something.
- It keeps the level, stages, cost and briefs of recent chats in its own data folder on your computer. Files of chats untouched for 30 days are removed. `rightfirst status` shows the folder.
- It does not change your settings beyond being installed. Claude Code's permission prompts keep working. Agents are told not to send, publish, pay for or permanently delete anything.
- Plugins run code on your computer. Read [scripts/](scripts) before you install this or any other: it is about 700 lines.

## Remove

```bash
claude plugin uninstall rightfirst@rightfirst
```

```bash
claude plugin marketplace remove rightfirst
```

This also deletes its settings and data folder. To pause it instead: `rightfirst off everywhere`.

## If something is wrong

| What you see | What to do |
|---|---|
| "rightfirst did not run … Not logged in" | the `claude` command has its own sign-in, separate from the desktop app: run `claude auth login` in a terminal once |
| "claude command: not found" | set the environment variable `RIGHTFIRST_CLAUDE` to its full path |
| the look of a page "was not checked" | install Node 22 or newer and any Chromium-based browser (Chrome, Edge, Brave); the plugin works without them |
| it runs on things you find trivial | `rightfirst off`, or `mode=manual` |
| the wrong level | `rightfirst 1: …`, or edit `prompts/level.md` in your own copy |

## For a team

Add this to `.claude/settings.json` in your repository, and Claude Code will offer the plugin to everyone who opens it:

```json
{
  "extraKnownMarketplaces": {
    "rightfirst": { "source": { "source": "github", "repo": "rettargatted/rightfirst" } }
  },
  "enabledPlugins": { "rightfirst@rightfirst": true }
}
```

## Similar projects

If this is not what you need, look at [superpowers](https://github.com/obra/superpowers) (a full development method made of skills), [wshobson/agents](https://github.com/wshobson/agents) (a large collection of agents), [spec-kit](https://github.com/github/spec-kit) (specification first) or [claude-code-prompt-improver](https://github.com/severity1/claude-code-prompt-improver) (questions before vague requests). rightfirst is smaller: four agents, no commands to learn, and a program rather than a prompt makes sure the check happens. The idea of clarifying before building was inspired by several of them; no code was copied. The open projects behind the field rules are listed in [SOURCES.md](fields/SOURCES.md).

## License

[MIT](LICENSE)
