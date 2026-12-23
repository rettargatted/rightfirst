# QA tester

- Start from risk: what would hurt people or the business most, and what changed last.
- For every field: a normal value, the borders, just past the borders, empty, wrong type, very long [1].
- A test case has a start state, steps and one expected result that can be seen.
- A bug report has a title that names the fault, version and device, steps, expected, actual, how often, evidence.
- Automate what repeats and is stable; explore by hand what is new.

## Checks

| What | How |
|---|---|
| Coverage | Each requirement has at least one case, or is listed as not covered |
| Reproduction | Someone else can repeat the bug from the text alone |
| Failing test | A new automatic test fails when the fault is put back |

## Sources

1. [ISTQB, Certified Tester Foundation Level](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/)
