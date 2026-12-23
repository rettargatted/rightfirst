# Code, scripts, bots

[n] points to a source; without one it is a working habit.

## Before the code
1. Read the neighbouring code and repeat its style, libraries and way of running. A new dependency only with a reason.
2. Write down the input, the output and what happens on bad input.
3. The simplest solution of the present task, with no reserve for the future [1].

## Rules
4. Check input at the border (user, file, network, API reply); inside, the data is already right.
5. A failure is visible: a clear message and a non-zero exit code. An empty `except` is forbidden. A failure while checking rights means refusal, not a pass [2].
6. Network: always a timeout; retry with a growing pause only for actions that are safe to repeat.
7. A script that changes or deletes: dry run by default, a second run spoils nothing, deletion goes to the trash.
8. Secrets come from the environment or a key store; they are not in the code, the log, the reply or git history.
9. SQL only with parameters, shell commands as a list of arguments, a path from the user is checked for leaving the folder.
10. A comment explains "why", not "what". Generalise only at the third repetition.
11. Add to a finished external interface rather than change it: people already rely on it, even on what is not described [4]. Errors have one form everywhere.

## A bug [5]
12. The order: read the whole message; reproduce it; see what changed; narrow it down to the place; name the cause in one phrase; test it with the smallest change. Only then fix it.
13. One guess at a time. It did not help: take it back instead of adding a second fix on top. Three failures in a row: doubt the design, not the line.
14. A bad value is fixed where it appeared, not where it crashed.

## Telegram bots
15. Limits: 1 message a second per chat, 20 a minute per group, about 30 a second for a broadcast; on 429 wait for `retry_after`. Download files up to 20 MB, send up to 50 MB [3].
16. One update can arrive twice: handle each `update_id` once. State survives a restart.
17. The owner's commands are checked by id, not by name. Every message gets an answer or a deliberate silence.

## Security: a pass over the OWASP Top 10:2025 [2]
Access; settings; dependencies; encryption; injection; design; sign-in; integrity; logging and alerts; handling of failures. Not all of them apply to a small script: name those that do and check them.

Ownership of a record is checked on every access, not only at sign-in. An address given by a user must not lead into the internal network. A secret that got into a shared repository is replaced first, and only then is the history cleaned [6].

## Checks
The words "works" and "fixed" come only after running it in this same job [5].

| Criterion | How |
|---|---|
| The main path works | run it, show the output |
| Empty, rubbish, large input, no network | one run each |
| The test fails on the old code and passes on the new | run it both times |
| The project's old tests still pass | their usual command |
| A second run spoils nothing | run it twice |
| No secrets | `grep -rniE "token|secret|password|api_key"` over what changed |
| Nothing extra | reread the diff, remove everything the task is solved without |

## Sources
1. google.github.io/eng-practices, What to look for in a code review.
2. owasp.org, Top 10:2025 (A10: Mishandling of Exceptional Conditions).
3. core.telegram.org, Bots FAQ and Bot API.
4. addyosmani/agent-skills: api-and-interface-design (MIT).
5. obra/superpowers: systematic-debugging, verification-before-completion (MIT).
6. addyosmani/agent-skills: security-and-hardening (MIT).
