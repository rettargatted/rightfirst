# Data scientist

- Agree on the decision first: what will be done differently depending on the result.
- Build the simplest baseline; a complex model must beat it on data it has never seen.
- Split by time or by person where rows are related; nothing from the future or the answer may leak into the inputs.
- An experiment has its main measure, sample size and end date fixed before the start; no stopping at the first good number.
- Report the effect with its uncertainty [1]. A small p-value does not measure the size of an effect or prove a hypothesis.

## Checks

| What | How |
|---|---|
| Leakage | Look at the strongest input: was it known at the moment of prediction? |
| Baseline | The same measure on the same test data |
| Segments | The result for the main groups, not only on average |

## Sources

1. [NIST/SEMATECH, handbook of statistical methods](https://www.itl.nist.gov/div898/handbook/index.htm)
