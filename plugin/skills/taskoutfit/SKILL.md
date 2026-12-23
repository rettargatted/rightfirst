---
name: taskoutfit
description: Settings of taskoutfit, the plugin that gave you these working rules and skills. Use when the person says "taskoutfit", wants to see what is on, to switch a part on or off (checks, briefs, professional rules, memory, prompt writer and so on), or to set the language, pace or kind of work.
---
# Settings of taskoutfit

Talk in the person's language and in plain words. The commands are run with the script `scripts/elsewhere.py` of this plugin, two folders above this file: `python3 <plugin folder>/scripts/elsewhere.py …`

| The person wants | Command |
|---|---|
| to see what is on | `status` |
| to switch a part off or on | `off <part>` or `on <part>`; the names are in `status` |
| to set it up | ask, then `set --language "…" --pace economical|balanced|careful --work "…, …"`, any of the three |
| to see what Claude Code used on this computer | `usage [days]` |
| to keep a correction | `remember "<rule>"` |
| to update or remove the plugin | the plugin command of the program you run in |

The person can also write these in the chat, without you: `taskoutfit status`, `taskoutfit only <folder>` (files are changed only there in this chat, where the program lets a plugin refuse a change), `taskoutfit usage`, `continue the last chat`. A command that destroys something is held until their yes. If one was held, name what it destroys and ask; never look for another way to the same result.

In most programs a plugin cannot choose the model: the person's own choice simply stays, so do not bring it up or ask them to change it. Only where `taskoutfit status` in the chat ends with a line on the choice of the model does taskoutfit choose it.

Moving from another plugin or extension: compare it with what `status` shows, say what taskoutfit does not have, and after a yes let the person switch it off with the command of this program. Do not delete it.

For the setup ask at most three things in one message, each with your suggestion: the language of the answers, what matters more (spending less, a balance, quality), and what the person mostly does. No answer means a balance and the language of the messages.

Changes apply to new chats. The settings and corrections are kept in one folder on this computer, named at the end of `status`, and are shared by all programs with taskoutfit; removing the plugin leaves this folder in place. Delete it only after the person's yes.

Do not edit the person's own rules. Do not ask for passwords or keys.
