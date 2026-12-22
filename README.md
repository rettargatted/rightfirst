# taskoutfit

<p align="center"><img src="assets/cover-en.png" alt="taskoutfit sets your AI assistant up for you, so a short request gets thought through and checked" width="100%"></p>

**You write one short line. Your AI works out what you really need, does it by the rules of the profession, and checks it before saying "done".**

A free add-on for Claude Code, GitHub Copilot, Codex, Gemini CLI, OpenCode and Cursor. It asks a few simple questions, sets your AI up for your work, and leaves everything you already have as it was.

[Install](#install) · [Before and after](#before-and-after) · [What is inside](#what-is-inside) · [Switch parts off](#switch-anything-off-and-back-on) · [For companies](#for-teams-and-companies) · [На русском](README.ru.md)

## Before and after

| You write | A usual chat often | With taskoutfit |
|---|---|---|
| "make a page for our coffee shop" | makes something at once, with invented prices, and never opens it on a phone | first decides who it is for and what must be on it, builds it, looks at it at phone and computer width, and tells you which facts are still missing |
| "still broken" | makes another guess | stops guessing, repeats the problem, finds the cause, fixes it and tries the same thing again |
| "write a script that sorts my photos" | says "done" when the code is written | runs it before answering, and tells you what it checked and what it did not |
| "prices in euros, I told you" | forgets it in the next chat | remembers, and every AI program you connected knows it too |
| "what's the difference between TCP and UDP?" | answers | answers. Nothing extra for simple things |

<p align="center"><img src="assets/tasks-en.png" alt="Three requests in Claude Code. A question about TCP and UDP: nothing extra. A script that sorts downloads: field rules and a check. A PowerPoint presentation: brief, field rules, worker, checks and an offered skill." width="100%"></p>

## Who it helps

- **You are not a programmer** and do not want to learn prompts, skills, agents and settings. You answer a few questions and write as usual.
- **You do different things**: a site today, a contract tomorrow, a report on Friday. One set covers 13 fields.
- **You work with clients** and a mistake is embarrassing. Big jobs are looked at by someone who did not make them.
- **You use several AI programs** and are tired of teaching each one the same things.
- **You run a team** and want everyone's AI to work by the same rules.

## Install

You need Python 3.9 or newer; a Mac has it once Apple's developer tools are installed.

### Claude Code

Paste this into a chat:

```
Install the taskoutfit plugin: run `claude plugin install taskoutfit --marketplace rettargatted/taskoutfit` in the shell and tell me when it is done.
```

Start a new chat and write anything. The setup begins by itself.

### Copilot, Codex, Gemini CLI, OpenCode, Cursor, or several at once

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
```

```bash
python3 ~/taskoutfit/install.py
```

It finds your programs, asks the questions, shows exactly what it will change and waits for your yes. Keep the folder: updates come through it.

### ChatGPT, Gemini or Claude on a website

After the `git clone` above, this makes a folder `taskoutfit-for-chats` with short rules to paste into the settings of your chat, and skills to upload where the site allows it:

```bash
python3 ~/taskoutfit/scripts/setup.py chat ~
```

## The first setup

About a minute. Every question has a suggested answer, and "decide yourself" is an answer too.

1. **What do you use AI for?** Websites, code, documents, research, business, study, or your own words.
2. **What matters more:** spending less, a balance, or quality?
3. **Take the recommended set, or go through each part?**
4. **Use it in your other AI programs too?** Asked only if you have them.

If you already have something that does the same job, yours stays and ours is switched off.

## What is inside

| Part | What it does for you |
|---|---|
| **checks** | chooses how much checking a request needs, from none to several independent reviewers |
| **briefs** | turns a short wish into a full description: for whom, what must be there, how to tell it is done |
| **professional rules** | websites, 3D, apps, code, business, marketing, presentations, data, texts, contracts, research, games, careers |
| **corrections** | you say it once, it is remembered |
| **working rules** | check instead of guessing, admit a mistake first, change nothing extra |
| **planner** | leads a big job through several chats without losing the thread |
| **prompt writer** | writes a ready prompt for another AI: pictures, video, voice, code |
| **strict check** | for health, money, law and deletion |
| **tool offers** | when a task needs a tool you lack, suggests one from a checked list of 30 and says what access it gets. Installs nothing without your yes |
| **my skills** | knows the skills you already have and uses the right one |
| **backups** | a weekly copy of your Claude settings on your own computer |

## Switch anything off, and back on

Write it in the chat, in ordinary words:

| Write | What happens |
|---|---|
| `taskoutfit off briefs` | this part is no longer used. It stays where it is and takes no part in your chats |
| `taskoutfit on briefs` | it is back, with everything it knew |
| `taskoutfit off` | silence in this chat |
| `taskoutfit off everywhere` | silence in all chats |
| `taskoutfit setup` | change your answers |
| `remember: no serif fonts` | a rule for all later chats |

In other programs say the same in your own words: "switch off briefs in taskoutfit".

## Which programs it works with

| Program | State | What you get |
|---|---|---|
| Claude Code | **checked** | everything, and a program that does not let a big job finish without its checks |
| GitHub Copilot CLI | **checked** | rules, corrections, professional rules, planner, prompt writer, strict check |
| Codex, Gemini CLI, OpenCode | experimental | the same as Copilot |
| Cursor | experimental | the same; you paste the rules once into its settings |
| Chat on a website | experimental | short rules and skills to upload |

*Checked*: installed, and seen to be loaded by the program itself. *Experimental*: made from the program's official documentation, not yet tried in it. [Tell us how it went](https://github.com/rettargatted/taskoutfit/issues).

## It does not touch what is yours

- In Claude Code it is a separate plugin with a folder of its own. Your `CLAUDE.md`, settings, skills and connectors stay as they are.
- In other programs it adds one marked block after your text and keeps a copy of the original. A skill of yours with the same name is not replaced.
- Removing it takes out only what it added. An automatic test compares the files before and after.
- No server, no statistics, no passwords. [Everything it reads, writes, runs and sends](SECURITY.md).

## For teams and companies

- **One setup for everyone**: a settings file for a repository or for every computer.
- **A fixed version**: an exact commit, no automatic updates, so nothing changes until you say so.
- **Limits**: choose how much checking is used and which parts nobody should have.
- **A clear list for your security people**: [SECURITY.md](SECURITY.md).

[How to set it up for a team](docs/TEAMS.md)

## Questions

**Does it cost anything?** The add-on is free. Checks use up the limit of your AI plan: [measurements](docs/MEASUREMENTS.md). To use less, choose "spend less" in the setup.

**How is it different from a big collection of skills?** You do not choose from hundreds of them. It is one small set that fits itself to the task, and you can switch off each part. [What we learned from the most popular projects](docs/RESEARCH.md).

**Can I keep my favourite skills?** Yes, and it will use them. Only do not run two systems that both decide how every task is done: switch off "checks" and "briefs" here if you already have such a system.

**Can I add my own field?** Yes, it is a text file: [how](fields/new-field.md).

**How do I update?** Claude Code: `claude plugin update taskoutfit@taskoutfit`. Other programs: `git -C ~/taskoutfit pull`, then `python3 ~/taskoutfit/install.py update`.

**How do I remove it?** Say "remove taskoutfit completely", or run `python3 ~/taskoutfit/install.py remove`. In Claude Code then also `claude plugin uninstall taskoutfit@taskoutfit`.

**Something does not work?**

| What you see | What to do |
|---|---|
| "Not logged in" | run `claude auth login` in a terminal once: the command has its own sign-in, separate from the desktop app |
| "claude command: not found" | put its full path into the environment variable `TASKOUTFIT_CLAUDE` |
| too much care for a small thing | start the message with `taskoutfit 1:`, a number from 0 to 4, or choose "spend less" |
| anything else | send `taskoutfit status`: it checks itself for free |

## More

[How it works](docs/HOW-IT-WORKS.md) · [Measurements and what has not been tried](docs/MEASUREMENTS.md) · [What we studied](docs/RESEARCH.md) · [Sources of the professional rules](fields/SOURCES.md)

[MIT licence](LICENSE). An independent project, not affiliated with Anthropic or the makers of the other programs. The letters in the pictures are Sofia Sans (SIL OFL 1.1).
