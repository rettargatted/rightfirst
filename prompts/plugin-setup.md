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
| to keep a correction | `remember "<rule>"` |
| to update or remove the plugin | the plugin command of the program you run in |

For the setup ask at most three things in one message, each with your suggestion: the language of the answers, what matters more (spending less, a balance, quality), and what the person mostly does. No answer means a balance and the language of the messages.

Changes apply to new chats. The settings and corrections are kept in one folder on this computer, named at the end of `status`, and are shared by all programs with taskoutfit; removing the plugin leaves this folder in place. Delete it only after the person's yes.

Do not edit the person's own rules. Do not ask for passwords or keys.
