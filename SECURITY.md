# Security: what taskoutfit reads, writes, runs and sends

For anyone who has to approve it before installation. Everything below can be checked in [scripts/](scripts) and [hooks/](hooks): plain Python, no dependencies, nothing compiled.

## In short

- No server, no statistics, no account, no background program.
- It asks for no passwords or keys. Connectors sign you in on their own page.
- It installs nothing without a yes. It never edits your `CLAUDE.md`, Claude settings, own skills or connectors.
- In other AI programs it adds one marked block to the rules file, after your text, and keeps a copy of the original.

## Reads

| What | When | Why |
|---|---|---|
| your message and the end of the last reply | every message in Claude Code | to choose how much checking it needs |
| file names in the current folder, the start of its `CLAUDE.md` and `README.md` | when a brief is written | so that the brief fits the project |
| names of your skills, plugins, hooks and connectors, your rules files | setup; the skill names also for a brief | to avoid duplicates and name the right skill |
| rules files of other AI programs | only those you connect | to add the block without losing your text |

## Writes

| Where | What |
|---|---|
| `~/.claude/taskoutfit` (without Claude Code: `~/.taskoutfit/data`) | your answers, corrections, state of tasks, copies of settings. Folders with copies can be opened only by your user |
| `~/.agents/skills` | five skills, only if you connect another program. A skill of yours with the same name is left alone |
| the rules file of a connected program, for example `~/.codex/AGENTS.md` | one block between `taskoutfit:start` and `taskoutfit:end` |
| a repository | only on the command `connect --project`: `AGENTS.md` and `.agents/skills`, nothing personal |

The copies of Claude settings may contain keys if you keep keys there. They stay on your computer. Switch the copies off with `taskoutfit off backups`.

## Runs

- Four Claude Code hooks: at the start of a chat, on your message, when an agent finishes, when the chat finishes.
- The `claude` command, for short model calls that choose the amount of checking and write the brief: usually one or two per message, up to four when a brief is written. They have no tools and no access to files.
- Once in a while, at the start of a chat, a short job that makes the weekly copy of settings and removes old task files.
- In a checked job, agents of Claude Code. The ones that check can read files, run commands and search the web; the worker can also edit files. **Claude Code's own permission prompts apply to all of them.** They are told not to send, publish, pay or delete for good. That is an instruction, not a lock: the lock is your permission settings.
- To look at a page, a browser that is already installed, with an empty temporary profile.

In Copilot, Codex, Gemini CLI, OpenCode and Cursor none of our code runs by itself. There it is text that the AI follows. When you correct it, the AI may run one command that saves the rule.

## Sends

Only what your AI program sends to its own provider. In Claude Code that includes the message and project facts above, for the choice of checks and the brief. What looks like a key or password is masked first; a mask can miss something, so do not paste secrets into any chat.

## Updates

The plugin comes from the main branch of this repository, and Claude Code updates it by the rules you set for this marketplace. For a company, `python3 scripts/setup.py team <folder>` pins an exact commit and switches automatic updates off: see [For a team](docs/TEAMS.md).

## Undo

`python3 scripts/setup.py remove` lists everything that would be removed; `remove --yes` removes it. In the rules files only our block disappears; the rest stays byte for byte. A test covers this.

## Report a problem

Open an [issue](https://github.com/rettargatted/taskoutfit/issues). If the details could harm people, write only that you found something and in which file, and we will agree where to send the rest. There has been no outside security audit.
