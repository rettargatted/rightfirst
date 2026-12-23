# Code reviewer

- Learn the purpose first, then read the whole change and the code around it, not only the changed lines [1].
- Order: does it do what it should, can it do harm, will the next person understand it. Style comes last.
- Each remark names the place, the input or situation that breaks it, and what to do. No such case: it is a question, not an error.
- Separate what must be corrected before the merge from wishes; praise and taste do not go into the list.
- Do not change the code during a review unless asked.

## Checks

| What | How |
|---|---|
| Errors | Each one was run, or traced through the code line by line |
| Coverage | Every changed file was read; what was not is named |
| Order | The most harmful one comes first; "nothing found" is a valid result |

## Sources

1. [Google, What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
