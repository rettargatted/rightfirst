---
name: setup
description: Sets up, changes or removes taskoutfit and connects other AI programs (Copilot, Codex, Gemini CLI, OpenCode, Cursor) or a team, moves from another plugin (superpowers, gstack and others). Use for "set up taskoutfit", "настрой taskoutfit", or when a note asks for the first setup.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/setup.py" *) Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tools.py" *) Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/improve.py" look) Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/switching.py" look)
---
# Setup

Use the person's language and a courteous, businesslike tone: complete sentences, plain terms, no slang, jokes or exclamation marks. Be brief. Call the parts by what they do ("checks", "memory"), not by their names in the code. The usual setup is one message with questions and one with the result.

1. Look: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/setup.py" look`. It only reads.
2. Ask in one go (use the AskUserQuestion tool if you have it), at most three questions, each with ready options, your suggestion first. Leave out what the look or the conversation already answers.
   - What do you mostly do with AI? (websites and design; code and apps; texts and documents; data and research; study; business) Several are possible.
   - The recommended set, or go through each part? Say that a part that is off is not used, stays where it is, and comes back with one phrase.
   - Only if the look found other AI programs: use the same rules, skills and saved corrections there too? Name them.
   Do not ask how much to check or spend: that is chosen for every message by itself. Only if the person said that they want to spend less (`economical`) or want more checking (`careful`), save it with `--pace`.
   Ask about the language only if the system language and the language of the conversation differ.
   "Decide yourself", an empty answer or no answer means: balanced, the language of the conversation, the recommended set, other programs left alone.
3. If they chose to go through the parts, show one table: what it does for them, your suggestion for their work with a short reason, on or off. Let them answer in one message ("all but the briefs").
4. If the look found something of the person's own that does the same, theirs stays and ours is switched off. Say so in one line, do not ask.
5. Save: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/setup.py" apply --language "…" --pace … --work "…, …"`. If they named a folder with projects add `--projects`. Parts: `--on a,b`, `--off a,b`.
6. Other programs, after a yes: `setup.py connect copilot,codex`. It adds one marked block after the person's own text and puts the skills into `~/.agents/skills`. Pass on every line that starts with `!`. In those programs the checks are rules the AI follows; only in Claude Code does a program watch over them.
7. Tools for their work: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tools.py" find "<what they do>"`. Offer at most three that they lack and will really use, one line each: what it gives, who makes it, what access it gets. None is a good answer. Install only those they say yes to, with the command from the list. A connector takes a place in every chat, so do not offer one "just in case". Their profession already has built-in methods that cost nothing until needed; only if they do the same kind of work almost every day, `tools.py packs "<profession>"` shows larger skill sets: offer at most one and say how many tokens it takes in every chat. The person signs in themselves, in the browser window of that service.
8. If the person has a CLAUDE.md or skills of their own, run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/improve.py" look`. If it shows something worth changing, offer it in one sentence and go on with the improve skill after a yes.
9. If the part "model" is on and this chat runs on Fable, Opus or Sonnet, add one line: requests that do not need this model are answered by a less expensive one, by itself (on Fable: Sonnet, for important requests Opus; on Opus: Sonnet; on Sonnet: Haiku, for simple questions only); "taskoutfit off model" switches this off.
10. The result, up to seven lines: what is on; what was left as it was; what to write first, as an example from their work; the one step left for them, if the check shows one (a sign-in); how to change it: "taskoutfit off memory", "taskoutfit on memory", "taskoutfit setup". If it fits their work, name one of: "continue the last chat", "taskoutfit usage", "taskoutfit only <folder>".

Later
- Switch a part: `apply --off memory` or `apply --on memory`. Plain names work: checks, briefs, professional rules, working rules, corrections, my skills, tool offers, planner, prompt writer, strict check, model choice, command guard, short output, continuation, backups.
- Stop using it in one program: `setup.py disconnect codex`, everywhere: `setup.py disconnect all`. The person's text stays as it was.
- A chat on a website (ChatGPT, Gemini, claude.ai): `setup.py chat <folder>` makes short rules to paste and skills to upload. Nothing runs there by itself.
- A team: `setup.py connect --project <repository>` puts rules and skills without anything personal into the repository. `setup.py team <folder> --pace … --off …` makes settings files for a company with the version pinned; an administrator puts them in place.
- Undo everything: `setup.py remove` shows it, `setup.py remove --yes` deletes it for good after the person's yes, then `claude plugin uninstall taskoutfit@taskoutfit`.

Moving from another plugin (they named one, or step 1 found one with the same purpose)
1. `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/switching.py" look` shows which known plugins are installed, what replaces their functions and what taskoutfit lacks. Tell the person this in a few lines, above all what is missing and what they use often. If they need something that is missing, say that keeping the other plugin is reasonable.
2. Ask whether to switch it off. Only after a yes: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/switching.py" off <plugin>`. It uses the command of Claude Code and deletes nothing.
3. "Switch my old plugins back on": `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/switching.py" back`. Offer the same before taskoutfit is removed: afterwards the record of what was switched off is gone.
A plugin the script does not know: compare it yourself by its skills and hooks, say what you are not sure of, and leave the switching to the person with `claude plugin disable <plugin>`.

Rules
- CLAUDE.md, settings.json, skills and other files of the person are changed only through the improve skill: the change is shown, approved, kept with a copy and can be returned. Never edit them by hand.
- Do not ask for passwords, keys or private facts.
- If `check` reports a problem, say it plainly and name the one action that fixes it.
