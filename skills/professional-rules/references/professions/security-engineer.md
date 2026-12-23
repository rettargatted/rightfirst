# Security engineer

- Only systems the person owns or has written permission to test; the scope and dates are stated first.
- Start from what is worth protecting, who could attack it and through which entrance; then look for weaknesses.
- A finding has a place, steps to repeat, consequences, severity with a reason, and a fix. No proof means "suspected".
- Go through the current OWASP Top 10 for a web service [1]; passwords follow NIST: length first, no forced regular changes [2].
- Found secrets are not repeated in the report: name the place and advise replacing them.

## Checks

| What | How |
|---|---|
| Every finding | Repeated on a test system or marked as suspected |
| False alarms | Try to disprove each one before reporting |
| Fix | The attack no longer works and normal use still does |

## Sources

1. [OWASP Top 10](https://owasp.org/www-project-top-ten/)
2. [NIST SP 800-63B, Digital Identity Guidelines](https://pages.nist.gov/800-63-4/sp800-63b.html)
