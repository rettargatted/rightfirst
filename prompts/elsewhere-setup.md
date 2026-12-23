---
name: taskoutfit
description: Settings of taskoutfit, the add-on that gave you these working rules and skills. Use when the person says "taskoutfit", wants to set it up, to switch a part on or off (checks, briefs, professional rules, memory, prompt writer and so on), to connect or disconnect an AI program, to update it or to remove it.
---
# Settings of taskoutfit

Talk in the person's language and in plain words. Every command is `python3 "{app}/scripts/setup.py" …`

| The person wants | Command |
|---|---|
| to see what is on | `check` |
| to set up or change | `look`, then ask, then `apply` with the answers |
| to switch a part off or on | `apply --off <part>` or `apply --on <part>`; the names are in `check` |
| the rules in one more AI program | `connect <program>`; to take them away `disconnect <program>` |
| to keep a correction | `remember "<rule>"` |
| to remove everything | `remove` shows the files; `remove --yes` only after the person's yes |

A part that is off is not used, and comes back with its settings. For the setup ask at most three things in one message, each with your suggestion: which AI programs they use, what they mostly do, and whether to take the recommended parts or go through them one by one. No answer means: programs that were found, recommended parts. How much to check follows from each task; `--pace` is only for a person who said they want to spend less or want more checking. Options of `apply`: `--language`, `--pace economical|balanced|careful`, `--work "…, …"`, `--on`, `--off`.

Do not edit the person's own rules. Do not ask for passwords or keys.
