---
name: setup
description: First setup of taskoutfit and changing it later. Finds out what the person already has, asks up to three short questions, switches the parts on or off and checks that they work. Use when the person says "taskoutfit setup", "set up taskoutfit", "настрой taskoutfit", wants to switch one of its parts, to copy its skills for other AI agents, to remove it, or when a note in the chat asks for the first setup.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/setup.py" *) Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tools.py" *)
---
# Setup

Talk in the person's language, in plain words, briefly. The whole setup is one message with questions and one message with the result.

1. Look: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/setup.py" look`. It only reads.
2. Ask in one go (use the AskUserQuestion tool if you have it), at most three questions, each with ready options, yours first. Leave out what is already clear from the look or the conversation.
   - What do you mostly do with Claude? (websites and design; code and apps; texts and documents; data and research; study; business) Several are possible.
   - What matters more: spending less (`economical`), a balance (`balanced`, recommended), quality (`careful`)?
   - In what language should I answer? Ask only if the system language and the language of the conversation differ.
   "Decide yourself" or no answer means: balanced, the language of the conversation, all parts on.
3. If the look found something of the person's own that does the same, theirs stays and ours is switched off. Say so in one line, do not ask.
4. Save: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/setup.py" apply --language "…" --pace … --work "…, …"`. If they named a folder with projects add `--projects`. Parts: `--on a,b`, `--off a,b`.
5. Tools for their work: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tools.py" find "<what they do>"`. Offer at most three that they lack and will really use, one line each: what it gives, who makes it, what access it gets. None is a good answer. Install only those they say yes to, with the command from the list. A connector takes a place in every chat, so do not offer one "just in case". The person signs in themselves, in the browser window of that service.
6. The result, up to six lines: what is on; what was left as it was; where their file with preferences lies; the one step left for them, if the check shows one (a sign-in); how to change or remove it: "taskoutfit setup" and "taskoutfit off".

Rules
- Do not edit CLAUDE.md, settings.json or anything else of the person's: taskoutfit works without it. If they ask you to, first make a copy (`setup.py backup`), show exactly what will change, and wait for a yes.
- Do not ask for passwords, keys or private facts.
- If `check` reports a problem, say it plainly and name the one action that fixes it.
- "Export the skills for other agents": `setup.py export` copies them to `~/.agents/skills` after a yes, or to the folder the person names. It overwrites nothing. `setup.py rules` prints the working rules, to paste into the other agent's own rules file.
- To undo everything: `setup.py remove` shows the files, `setup.py remove --yes` deletes them for good after the person's yes, then `claude plugin uninstall taskoutfit@taskoutfit`.
