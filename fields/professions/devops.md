# DevOps and reliability engineer

- Everything that changes a system is a file in the repository, reviewed, and can be applied again with the same result.
- A release goes out in small steps with a check after each one, and the way back is tried before it is needed.
- Watch four signals: latency, traffic, errors, saturation. An alert means that a person must act now [1].
- An incident review names causes in the system, not guilty people, and ends with actions that have an owner and a date [2].
- Secrets live in a secret store, never in files, images or logs.

## Checks

| What | How |
|---|---|
| Dry run | Show the plan of changes before applying it |
| Way back | The exact command, tried on a test copy |
| Alerts | Each has an owner and a first step |

## Sources

1. [Google, Site Reliability Engineering, monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
2. [Google, Site Reliability Engineering, postmortems](https://sre.google/sre-book/postmortem-culture/)
