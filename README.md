<p align="center"><a href="#installation"><img src="assets/cover-en.png" alt="taskoutfit: professional standards for every AI request. An example of a job ticket: request, level, brief, rules and checks." width="100%"></a></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>A quality layer for AI assistants. It defines the task, applies the rules of the relevant profession and verifies the result before it is reported as complete.</b></p>

<p align="center" id="languages">
<b>English</b> · <a href="docs/i18n/uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="docs/i18n/zh.md">简体中文</a> · <a href="docs/i18n/es.md">Español</a> · <a href="docs/i18n/pt.md">Português (Brasil)</a> · <a href="docs/i18n/fr.md">Français</a> · <a href="docs/i18n/de.md">Deutsch</a> · <a href="docs/i18n/ja.md">日本語</a> · <a href="docs/i18n/ko.md">한국어</a> · <a href="docs/i18n/hi.md">हिन्दी</a> · <a href="docs/i18n/it.md">Italiano</a>
</p>

## Installation

**One message to your AI.** Copy this text and send it to the AI program you use. It identifies the program, installs the plugin and sets it up. The program may ask you to approve its commands.

```text
Install and set up taskoutfit for me: https://github.com/rettargatted/taskoutfit
Read https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md and follow the part for the program you run in.
Do every step yourself, choose the recommended settings and check the result. Turn to me only for what you cannot do without me.
Keep my settings, files and other plugins as they are.
If you have no access to my computer, nothing can be installed. Say so in one sentence, name Claude Code, Codex and Gemini CLI as programs where this message installs everything, and from now on follow the rules from that page in this chat.
If the page does not open either, follow these rules in this chat from now on: judge a request by its goal, check facts, compute figures, compare the result with the request and name what was not checked.
```

A chat on a website cannot install programs. There the same text applies the rules to the current chat.

<p align="center">
<a href="https://github.com/rettargatted/taskoutfit/releases"><img src="https://img.shields.io/github/v/release/rettargatted/taskoutfit?style=flat-square&label=release&color=0d2b45" alt="Latest release"></a>
<a href="https://github.com/rettargatted/taskoutfit/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/rettargatted/taskoutfit/test.yml?branch=main&style=flat-square&label=tests" alt="Status of the automatic tests"></a>
<a href="docs/PROFESSIONS.md"><img src="https://img.shields.io/badge/professions_and_tasks-142-ffc21a?style=flat-square" alt="142 professions and tasks"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-0d2b45?style=flat-square" alt="MIT licence"></a>
</p>

<p align="center">
<a href="#installation">Installation</a> · <a href="#how-it-works">How it works</a> · <a href="#professions-and-tasks">Professions</a> · <a href="#existing-configuration">Existing configuration</a> · <a href="#compatibility">Compatibility</a> · <a href="#for-organisations">For organisations</a>
</p>

## Manual installation

<a id="other-programs"></a>
For installation by yourself, open the section that suits you. Afterwards open a new chat.

<details>
<summary><b>Claude Code</b></summary>

Run in a terminal, then open a new chat. A short setup starts with the first message.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

Run in a terminal:

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

Open the Command Palette, choose **Chat: Install Plugin from Source** and enter this address:

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

Run in a terminal, then enter `/hooks` in Codex and approve the hooks of taskoutfit:

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

Run in a terminal and confirm the installation when the program asks:

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

Run in a terminal, then restart Cursor:

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

Run in a terminal:

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

Run in a terminal and confirm the installation when the program asks:

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

Run in a terminal:

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

Run in a terminal and confirm the installation when the program asks:

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>Several programs at once, as text only</b></summary>

The installer adds the rules and skills to the programs it finds, without code that runs by itself. It shows every planned change and proceeds only after your confirmation.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>Chats on websites: ChatGPT, Gemini, Claude</b></summary>

The commands create the folder `taskoutfit-for-chats` with concise rules for the settings of the chat and skills to upload where the service supports them.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

Scope and status of each plugin: [PLUGINS](docs/PLUGINS.md)

Requirement: Python 3.9 or later. No other dependencies.

<details>
<summary><b>What the setup asks</b></summary>

The message for an AI selects the recommended answers without questions. After a manual installation there are three, each with a recommended answer:

1. The main areas of work.
2. The recommended configuration, or a choice of individual components.
3. Whether to connect the other AI programs found on the computer.

The depth of verification is not among the questions: it is determined for each request. A general preference for lower usage or for more verification can be stated in the chat at any time.

Where an existing tool already performs the function of a component, the existing tool is kept and the component is switched off.

</details>

## The difference in practice

| Request | Frequent outcome without rules | With taskoutfit |
|---|---|---|
| "Make a page for our coffee shop" | A page is produced at once, with invented prices and no check on a phone | Audience, content and acceptance criteria are defined first. The page is reviewed at phone and desktop width, and missing facts are listed |
| "Still broken" | Another assumption is tried | The fault is reproduced, its cause established and corrected, and the original scenario repeated |
| "Write a script that sorts my photos" | The code is reported as finished once written | The script is run before delivery. The answer states what was verified and what was not |
| "Prices in euros, as I said before" | The instruction is lost in the next chat | The instruction is stored and applied in later chats and in the other connected programs |
| "What is the difference between TCP and UDP?" | An answer | An answer, with no additional process |

## How it works

<p align="center"><img src="assets/demo-en.gif" alt="A recording of one task. The request is an overdue receivables report. Level 2 and the rules for data and accounting are selected. The report is made; a separate check finds three errors: a share of 57% that should be 56%, two invoices missing from the call list and an unmentioned merge of customer names. They are corrected, and the answer states what was checked and what was not." width="100%"></p>

<p align="center"><sub>One real task, shortened. <a href="docs/MEASUREMENTS.md#two-tasks-with-the-english-version">Details of the run</a></sub></p>

Each request receives one of five levels, according to the amount of work and the cost of an error. The selection is automatic and requires no commands. A question and an ordinary task receive only a short instruction to work without unnecessary steps; an important task receives professional rules and an independent check; in Claude Code each request is also assigned to a suitable model, never above the one selected for the chat ([table](docs/HOW-IT-WORKS.md#which-model-answers)); a critical project receives a brief, separate agents for the work, its review and its testing, and a council of three.

<p align="center"><img src="assets/levels-en.png" alt="Five levels. Level 0, a question: no additions. Level 1, a script: no additions. Level 2, a refund claim: rules and a checker. Level 3, a habit tracker page: brief, rules, agent, checker and tester. Level 4, an online shop with card payments: all of these and a council." width="100%"></p>

In Claude Code the order of checks is enforced by the program: at levels 2 to 4 it returns the work while a required check is outstanding. The number of returns is limited, and any check that was not completed is named in the answer. [Technical description](docs/HOW-IT-WORKS.md)

## Professions and tasks

Rules for 142 professions and tasks supplement 13 detailed standards for websites, 3D, applications, code, business, marketing, presentations, data, texts, contracts, research, games and careers. The applicable rules are selected from the wording of the request, and only those are loaded. Each card contains working rules, a table of checks and its sources.

Each profession also has three working methods, 426 in total: the order of steps for a typical task, the questions to settle first and the contents of a finished result. A request receives the card and the one method that fits it, about 1,200 characters. All other cards and methods stay on disk and take no space in the chat.

For daily work in one field, the list also names open skill sets by other authors for 52 professions, with the licence and the space each set takes in every chat. They are optional and are installed only with your consent.

<p align="center"><a href="docs/PROFESSIONS.md"><img src="assets/professions-en.png" alt="The list of 142 professions and tasks in 13 groups; the same list as text is in docs/PROFESSIONS.md" width="100%"></a></p>

[Full list with methods and skill sets](docs/PROFESSIONS.md) · [Sources](fields/SOURCES.md) · [Adding a profession](fields/new-field.md)

Cards for health, law, finance and construction contain general working rules. They do not replace a licensed specialist.

## Components

| Component | Function |
|---|---|
| **checks** | Determines the depth of verification for each request, from none to several independent reviewers |
| **briefs** | Develops a short request into a specification: audience, content, limits and acceptance criteria |
| **professional rules** | Applies the standards of the relevant profession or type of result |
| **corrections** | Stores the corrections made by the user and applies them in later work |
| **working rules** | Requires verification instead of assumption, open correction of errors and no changes beyond the request |
| **planner** | Manages large projects across several chats |
| **prompt writer** | Prepares prompts for other AI tools: images, video, voice and code |
| **strict check** | Provides an extended review for health, money, law and irreversible deletion |
| **tool offers** | Recommends a tool from a reviewed list of 30 when a task requires one, and states the access it receives. Installation requires approval |
| **my skills** | Takes the skills already installed into account and selects the suitable one |
| **model choice** | In Claude Code, assigns each request to a suitable model. Chat on Fable: Sonnet for ordinary requests, Opus for important ones, Fable for the most demanding. Chat on Opus: Sonnet for ordinary requests, Opus for the rest. Chat on Sonnet: Haiku for simple questions, Sonnet for the rest |
| **command guard** | Holds a command that would destroy work until you agree: deleted folders, discarded changes, rewritten history of a remote branch, dropped tables |
| **short output** | Shortens long output of tests, builds and installers before the model reads it. Errors stay whole, and the full text is kept in a file |
| **continuation** | Notes where a chat stopped, so that the next one in the same folder can go on |
| **backups** | Creates a weekly local copy of the Claude settings |

Every component can be switched off and on in the chat:

| Message | Effect |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | Switches one component off or on; its data is retained |
| `taskoutfit off` | Suspends taskoutfit in the current chat |
| `taskoutfit off everywhere` | Suspends taskoutfit in all chats |
| `taskoutfit 1: <task>` | Sets the level manually, from 0 to 4 |
| `remember: <rule>` | Stores a rule for all later chats |
| `continue the last chat` | Goes on where the previous chat in this folder stopped |
| `taskoutfit only <folder>` / `taskoutfit only off` | Limits changes of files to one folder, or removes the limit |
| `taskoutfit usage` | Shows the use of the last days by model and project, from local records |
| `switch from <plugin> to taskoutfit` | Compares it with an installed plugin, then switches that one off after your approval. `switch my old plugins back on` reverses this |
| `taskoutfit setup` | Changes the answers given during setup |
| `taskoutfit status` | Runs a self-check, without model calls |

## Existing configuration

taskoutfit works with the configuration already in place and can improve it. On the request "improve my CLAUDE.md", or during setup in Claude Code, it reviews `CLAUDE.md`, rules, skills and agents and proposes additions and corrections: missing basic rules, contradictions, instructions too vague to follow, skills that are not selected because of an unclear description.

1. **Review.** Each proposal is presented as an exact comparison of the lines before and after, with the reason.
2. **Approval.** Each file is changed only after separate approval, and only as presented.
3. **Return.** The earlier version is kept and is restored on the request "restore my files" or when taskoutfit is removed. A file edited in the meantime is not overwritten; the location of its earlier version is reported instead.

Permissions, hooks, access settings and files of other plugins are excluded from these changes. Without approval, existing files remain unchanged in Claude Code. In other programs the installer adds one marked section to the instruction file after confirmation.

## Moving from another project

For twelve well-known projects, among them superpowers, gstack, oh-my-claudecode, claude-mem and caveman, a [table](docs/SWITCHING.md) shows which function here corresponds to each function there, and what taskoutfit does not have. The other plugin is switched off only after approval, nothing of it is deleted, and one message switches it back on.

## Compatibility

| Program | Status | Rules, cards, skills | Who selects the model |
|---|---|---|---|
| Claude Code | **checked** | All components, with enforced verification | taskoutfit, for each request |
| Gemini CLI | **checked** | Verification returns the work once | taskoutfit: simple questions go from Pro to Flash (experimental) |
| OpenCode | **checked** | Without the return of unchecked work | taskoutfit: simple questions go to a less expensive model of the same provider (experimental) |
| GitHub Copilot CLI | **checked** | Verification returns the work once | the model you chose |
| VS Code | experimental | The same as Copilot CLI | the model you chose |
| Cursor | experimental | The same; the card is selected by the model | the model you chose |
| Codex | **checked** | The same, without agents | the model you chose |
| Qwen Code, Google Antigravity | experimental | The same as Copilot CLI | the model you chose |
| Factory Droid | experimental | The same as Copilot CLI | the model you chose |
| Web chats | experimental | Concise instructions and skills to upload | the model you chose |

Codex, Copilot, VS Code, Cursor, Qwen Code, Factory Droid and Antigravity do not let a plugin change the model of a request: there your own choice stays, only this function is absent, and everything else works. The command guard, short output and continuation are described [for each program](docs/PLUGINS.md#what-works-where).

*Checked*: installed and confirmed to be loaded by the program; outside Claude Code a local stand-in took the place of the model. *Experimental*: built to the official documentation of the program and not yet confirmed in it. [Reports are welcome](https://github.com/rettargatted/taskoutfit/issues).

## Security and privacy

- No server, account, telemetry or background service. Plain source code without dependencies.
- No passwords or keys are requested.
- All data is stored locally and can be removed in full with one command.

[Complete list of what is read, written, run and sent](SECURITY.md)

## For organisations

- **Uniform configuration** for a repository or for every computer, through managed settings.
- **Version control**: a fixed commit with automatic updates switched off.
- **Policy**: a limit on the depth of checking and a list of components that are not permitted.

[Deployment guide](docs/TEAMS.md)

## Questions

<details>
<summary><b>What does it cost?</b></summary>

taskoutfit is free. In a Claude Code chat on Opus an ordinary request used 45 to 61% less than without taskoutfit, because Sonnet answers it; an important one used 10 to 14% more, because Opus does the work and a check follows. In a chat on Sonnet a simple question used 82 to 88% less, because Haiku answers it; other requests are not less expensive there: [measurements](docs/MEASUREMENTS.md#cost-since-080). A request for lower usage, stated in the chat, limits them.

</details>

<details>
<summary><b>How does it differ from a collection of skills?</b></summary>

A collection leaves the choice to the user. taskoutfit selects the rules, the depth of checking and the executor for each request, and loads only what that request requires. [Comparison with the projects studied](docs/RESEARCH.md).

</details>

<details>
<summary><b>Can it be combined with other skills and systems?</b></summary>

Installed skills remain available and are used where suitable. Two systems that both control the course of every task should not run together: in that case switch off "checks" and "briefs" here.

</details>

<details>
<summary><b>How is it updated or removed?</b></summary>

| | Claude Code | Other programs |
|---|---|---|
| Update | `claude plugin update taskoutfit@taskoutfit` | `git -C ~/taskoutfit pull`, then `python3 ~/taskoutfit/install.py update` |
| Remove | the message "remove taskoutfit completely", then `claude plugin uninstall taskoutfit@taskoutfit` | `python3 ~/taskoutfit/install.py remove` |

</details>

<details>
<summary><b>Troubleshooting</b></summary>

| Symptom | Solution |
|---|---|
| "Not logged in" | Run `claude auth login` in a terminal once. The command has its own sign-in, separate from the desktop application |
| "claude command: not found" | Set the environment variable `TASKOUTFIT_CLAUDE` to the full path of the command |
| Excessive checking of a minor task | Begin the message with `taskoutfit 1:`, or ask for lower usage in the chat |
| Any other problem | Send `taskoutfit status`, then [open an issue](https://github.com/rettargatted/taskoutfit/issues) with its answer |

</details>

## Documentation

| Document | Content |
|---|---|
| [How it works](docs/HOW-IT-WORKS.md) | Architecture, levels, settings, commands, files |
| [Plugins for other programs](docs/PLUGINS.md) | Installation, scope and status for nine programs |
| [Moving from another project](docs/SWITCHING.md) | Twelve projects: what replaces what, and what is missing |
| [Professions and tasks](docs/PROFESSIONS.md) | All 142 cards |
| [Measurements](docs/MEASUREMENTS.md) | Results, usage and what has not been tested |
| [Research](docs/RESEARCH.md) | Projects studied and the decisions drawn from them |
| [Security](SECURITY.md) | Data, access and removal |
| [Deployment guide](docs/TEAMS.md) | Configuration for organisations |

<sub>[MIT licence](LICENSE). An independent project, not affiliated with Anthropic or the makers of the other programs. Typeface in the images: Sofia Sans (SIL OFL 1.1).</sub>
