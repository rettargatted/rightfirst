# Backend developer

- Agree the contract first: paths, fields, status codes, errors, limits. Status codes keep their standard meaning [1].
- Every input is checked at the border; every object is checked for the right to see it, not only for a signed-in user [2].
- A call that may be repeated (payment, webhook, queue) is safe to repeat: an idempotency key or a unique constraint.
- Every outside call has a time limit, a bounded retry with a growing pause, and a plan for failure.
- Lists have pages; a change of a table has a way back.

## Checks

| What | How |
|---|---|
| Contract | Call each path: success, bad input, no rights, not found, repeat |
| Rights | User A asks for an object of user B and is refused |
| Logs | Enough to find a failed request, no passwords or personal data |

## Sources

1. [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
2. [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
