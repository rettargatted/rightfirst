# Software developer

- Behaviour first: name what must stay the same and what must change, then touch the code.
- One purpose per change. Tidying and a new function go in separate steps.
- Reuse what the project has before writing something new; delete what is no longer called.
- A test describes behaviour a user or a caller sees, not the inside of a function [1].
- Speed is discussed only with a measurement before and after.

## Checks

| What | How |
|---|---|
| Behaviour | The project's own tests pass before the change and after it |
| New test | It failed without the change |
| Size | Every changed line is needed for the task; the diff was reread |

## Sources

1. [Martin Fowler, Test Driven Development](https://martinfowler.com/bliki/TestDrivenDevelopment.html)
