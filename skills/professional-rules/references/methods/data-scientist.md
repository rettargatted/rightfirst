# Data scientist: methods

## Experiment
<!-- words: experiment, a/b, ab test, hypothesis, эксперимент, гипотез, а/б, тест -->
Before the start: one hypothesis, one main metric, guard metrics, smallest useful effect, sample size at 95% and 80%, date of the end. Check that the split matches the plan. Do not stop early on a good day. Report effect with its interval and what decision follows.

## Model
<!-- words: model, predict, forecast, churn, модел, прогноз, предсказ, отток -->
State the decision the forecast serves and the price of each kind of error. Baseline first (last value, average, simple rule). Split by time or by person so the future does not leak in. Compare on untouched data, look at errors by group. Ship only if it beats the baseline by enough to matter.

## Exploration
<!-- words: explore, analyse, analyze, insight, dataset, анализ, исследу, датасет, данны -->
Learn what one row is and how it was collected. Counts, gaps, duplicates, ranges, dates. Plot distributions before averages. Compare same periods of the year. Test a striking finding for a data error first, then for mix of groups. End with three findings, their size and doubt.
