# Plugins for other programs

The plugin contains the working rules, 142 profession cards, five skills and, where the program supports them, three agents (checker, tester, council). It also does by itself, without model calls of its own:

1. **At the start of a chat** it gives the program the working rules, your settings and your saved corrections.
2. **With each request** it adds the card of the relevant profession, chosen by the words of the request. A question that needs no card gets nothing.
3. **At the end** it returns the work once if something was made and the answer does not say what was checked.
4. **Before a command** it holds one that would destroy work until you agree, and keeps changes inside one folder if you asked for that.
5. **After a command** it shortens long output of tests, builds and installers. The full text stays in a file.
6. **Between chats** it notes where a chat stopped; `continue the last chat` goes on from there.

Requirement: Python 3.9 or later, available as `python3`. macOS and Linux; Windows has not been tested.

| Program | Rules at the start | Card with the request | Return of unchecked work | Agents | Status |
|---|---|---|---|---|---|
| GitHub Copilot CLI | yes | yes | yes | yes | started; a local stand-in took the place of the model |
| VS Code (Copilot) | yes | yes | yes | yes | experimental |
| Codex | yes | yes | yes | not supported in plugins | started; a local stand-in took the place of the model |
| Gemini CLI | yes | yes | yes | yes | started; a local stand-in took the place of the model |
| Qwen Code | yes | yes | yes | yes | experimental |
| Factory Droid | yes | yes | yes | yes | experimental |
| Google Antigravity | yes | yes | yes | yes | experimental |
| Cursor | yes | through a skill the model selects | yes | yes | experimental |
| OpenCode | yes | yes | no | yes | started; a local stand-in took the place of the model |

## What works where

| Program | Who selects the model | A command that would destroy work | Long output |
|---|---|---|---|
| GitHub Copilot CLI, VS Code | a plugin cannot. Choose **Auto** in the list of models | the program asks you | shortened; Copilot CLI also does this itself |
| Codex | a plugin cannot. `/model` for the chat; `default_subagent_model` in the section `[agents]` of `~/.codex/config.toml` for agents | refused until you say yes | shortened |
| Gemini CLI | taskoutfit: a simple question goes from a Pro model to Flash, everything else keeps your model | refused until you say yes | shortened |
| OpenCode | taskoutfit: a simple question goes to a less expensive model of the same provider, everything else keeps your model | refused until you say yes | shortened |
| Qwen Code | a plugin cannot for a message. The checking agents use the fast model, set with `/model --fast` | the program asks you | shortened |
| Google Antigravity | a plugin cannot for a message. The checking agents use Flash | the program asks you | shortened |
| Factory Droid | a plugin cannot. `/settings`, **Subagents**: Droid selects the model for agents by complexity | refused until you say yes | the program does not allow it |
| Cursor | a plugin cannot. Choose **Auto** in the list of models | the program asks you | the program does not allow it |

One yes releases one command, within an hour. `taskoutfit off model`, `off guard`, `off output` and `off resume` switch the parts off; `taskoutfit status` shows the line for your program.

These functions were added in 0.10.0. The guard was tried in Copilot CLI itself, with a stand-in for the model; in the other programs they are **experimental**: their documented events are simulated in the tests.

*Experimental*: written to the official documentation of the program; its documented events were simulated in the [tests](../tests/plugins.py), but the plugin has not been started in the program itself. [Reports are welcome](https://github.com/rettargatted/taskoutfit/issues).

## Installation

Open a new chat after installing. A program may ask you to approve the plugin or its hooks; without that approval only the skills work.

### GitHub Copilot CLI

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

### VS Code

Open the Command Palette, choose **Chat: Install Plugin from Source** and enter `https://github.com/rettargatted/taskoutfit`.

### Codex

```bash
codex plugin marketplace add rettargatted/taskoutfit
```

Then start Codex, enter `/plugins` and install taskoutfit. Enter `/hooks` and approve its hooks, also after an update that changes them.

### Gemini CLI

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

### Qwen Code

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

### Factory Droid

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

### Google Antigravity

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

### Cursor

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

Then restart Cursor. In a company account, an administrator may have to permit local plugins. A team can instead import the repository as a team marketplace.

### OpenCode

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

This is the command of version 2. The module also has an entry for version 1, from 1.18.29.

## Use

The phrases are the same as in Claude Code: `taskoutfit status`, `taskoutfit off`, `taskoutfit off everywhere`, `taskoutfit off professional rules`, `remember: <rule>`. Where the program permits it, they are answered without the model.

Settings and corrections are shared by all programs on the computer.

## Plugin or installer

`install.py` remains for connecting several programs at once: it adds the rules as text and the skills, and runs nothing by itself. Use one of the two for a program. If both are present, the plugin does not repeat the rules, but the skills appear twice.

## Update and removal

Use the plugin commands of the program, for example `copilot plugin update taskoutfit` and `copilot plugin uninstall taskoutfit`. For Cursor, Qwen Code and Google Antigravity, run `git pull` in the downloaded folder and install again. Settings and corrections stay in `~/.taskoutfit` (or `~/.claude/taskoutfit` if Claude Code is used) and can be deleted by hand.

## How it is built

`scripts/build.py` makes every version from the same rules, skills and cards. Codex, Copilot, VS Code, Cursor, Factory Droid and OpenCode read the folder [`plugin/`](../plugin); Gemini CLI, Qwen Code and Antigravity need the extension at the root, so they have the branches `gemini`, `qwen` and `antigravity`. All hooks call one script, [`scripts/elsewhere.py`](../scripts/elsewhere.py).
