# taskoutfit

A quality layer for Claude Code. It defines the task, applies the rules of the relevant profession and verifies the result before it is reported as complete.

## What it does

- Chooses for each message how much checking the work needs: none for a question, more for work whose mistakes are costly.
- Adds the rules of the profession concerned. There are cards for 142 professions and tasks, each with three working methods.
- Returns work once if the answer does not say what was checked. Agents check larger jobs: `checker` compares the result with the request, `tester` runs it, `council` proposes improvements.
- Assigns each request to a suitable model, never above the one selected for the chat: Sonnet for ordinary requests in a chat on Opus or Fable, Haiku for simple questions in a chat on Sonnet. `taskoutfit off model` switches this off.
- Holds a command that would destroy work until you agree, shortens long output of tests, builds and installers, and notes where a chat stopped so that the next one can go on. `taskoutfit off guard`, `off output` and `off continuation` switch these off.
- Provides skills for setup, planning, prompts and an independent full check.

## Requirements

Python 3.9 or later as `python3`. Checked on macOS; Linux passes the automatic tests; Windows was not tested.

## Installation

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

## Use

Open a new chat. A short setup starts with the first message and can be skipped. Then write as usual.

| Message | Effect |
|---|---|
| `taskoutfit status` | what is on, how many tasks ran and what the additional model calls cost |
| `taskoutfit off`, `taskoutfit on` | switches it off or on in this chat |
| `taskoutfit off everywhere` | switches it off in all chats |

## What it runs, sends and stores

- **Hooks.** Four Claude Code hooks run `scripts/taskoutfit.py`: at the start of a chat, on your message, when an agent finishes and when the chat finishes. Two run `scripts/guard.py`: before and after a command or a file change.
- **Notes.** For each project folder the last request and the end of the last answer of up to three chats are kept on this computer for 30 days.
- **Module.** `hooks/model.js` applies the choice of the model to the requests of a chat. It changes only the model, reads no messages and sends nothing.
- **Model calls.** The hook runs the `claude` command you are signed in with, for short calls that choose the amount of checking and write a brief: usually one or two per message, up to four with a brief. They receive your message, the end of the last reply and, for a brief, the file names in the current folder and the start of its `CLAUDE.md` and `README.md`. They have no tools. These calls and the checks count towards your usage: see the [measurements](https://github.com/rettargatted/taskoutfit/blob/main/docs/MEASUREMENTS.md).
- **Network.** The plugin has no server, statistics or account and sends nothing to any other service.
- **Files.** Your settings, corrections and copies of your Claude settings stay in `~/.claude/taskoutfit`. The copies may contain keys if you keep keys in your settings; `taskoutfit off backups` stops them.
- **Changes.** Instruction files and settings are changed only on request, one file at a time, after the difference is shown and approved. Every change can be reversed. Permissions, sandbox settings and hooks are refused.
- **Other tools.** Skills and connectors by other authors are only proposed. Nothing is installed without approval.

The complete list is in [SECURITY.md](SECURITY.md).

## Removal

Before uninstalling write "remove taskoutfit completely" in a chat: it reverses the changes to your files. Then uninstall the plugin.

## Source

This branch is made by `scripts/build.py` from the [main repository](https://github.com/rettargatted/taskoutfit), which also has the tests, the documentation and the packages for other programs. Licence: MIT.
