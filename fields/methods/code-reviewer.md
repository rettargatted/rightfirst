# Code reviewer: methods

## Review of a change
<!-- words: review, changes, diff, pull, commit, ревью, изменени, проверь -->
Read the request, then `git diff` against the base, then the callers of what changed. Go through: wrong or missing cases, bad input, failures of the network and the disk, two at once, access rights, old data and old callers, tests that would not notice a break, code the task does not need. Try to break each suspicion before writing it down. Answer: verdict in one line, errors by harm with file and line, then wishes.

## Security review
<!-- words: security, vulnerab, secur, безопасн, уязвим -->
Follow what comes from outside to where it is used: queries, commands, paths, pages, addresses. On every access check who owns the record. Look for secrets in code and history, weak settings, errors that let through, old dependencies with known holes (`npm audit`, `pip-audit`). For each finding: how it is used by an attacker, how bad it is, the correction. Test only the person's own system.

## Audit of a project
<!-- words: audit, codebase, project, repository, аудит, проект, репозитор, кодов -->
Draw the map first: entry points, how data moves, what is stored, how it is run and released. Run the tests and the build. Then look where a failure costs most: sign-in, money, deletion, data formats, places changed most often in the history. Answer: the map on half a page, up to ten findings by harm with file and line, what is good and stays, what to do first. Name what was not read.
