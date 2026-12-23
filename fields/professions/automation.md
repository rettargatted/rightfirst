# Automation specialist

- Describe the process by hand first: what starts it, steps, exceptions, who answers for it. Do not automate a step nobody needs.
- Count what it saves: minutes × times a month against the price and the upkeep.
- Each flow has protection from doubles, a message about failure and a person who gets it.
- Rights only for the needed accounts; keys stay in the service's own store.
- Anything that sends, pays or deletes waits for a person's yes, at least at first.

## Checks

| What | How |
|---|---|
| Test run | On sample data, with an empty value, a double and a failure |
| Limits | The number of runs a month fits the plan |
| Off switch | How to stop it and what is left undone |

## Sources

- Further reading: [n8n, error handling in flows](https://docs.n8n.io/flow-logic/error-handling/)
