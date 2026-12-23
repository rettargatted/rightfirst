# Data, spreadsheets, charts

[n] points to a source; without one it is a working habit.

## Before the calculation
1. What is the question, and what decision will the answer change? No decision: ask whether the analysis is needed.
2. Look at the data before drawing conclusions: number of rows, period, units, gaps, repeats, extremes, what one row means. Do not change the original, work on a copy.
3. Name every exclusion of rows with a number: "removed 14 repeats out of 1,203".
4. The definition of the metric is written before the calculation: who counts, over what period, what is in the denominator.

## Calculation
5. A share always comes with its base: "12% (6 of 50)". Few observations: say so.
6. With a skew, replace the mean with the median or show both. Compare equal periods; an unfinished month is not compared with a full one.
7. A link is not a cause. Name another explanation.
8. Recount the total a second way: the parts add up to the whole, the order of magnitude is reasonable.
9. An extreme value is explained first: an error, a rare case or another group. Do not delete it silently [2].
10. Common traps: repeats after joining tables; only the "survivors" are visible; an average of averages; a changed denominator; different time zones [2].
11. A forecast is given as a range and compared with a simple "same as last time" [2].

## Spreadsheet
12. One header row, no merged cells, empty rows or columns [1]. One cell, one value; the unit is in the header.
13. Numbers to the right, the same number of decimals, a thousands separator; text to the left.
14. In a workbook: raw data, assumptions and calculation are on different sheets; numbers are not typed inside formulas. Totals are formulas, not ready numbers; every typed number has its source beside it [3].
15. Someone else's workbook: its look and formulas are kept, only input cells change [3].

## Chart
16. A heading with the conclusion, a subheading with what is shown, where and when [1].
17. Comparison: bars in descending order, unless there is a natural one. Time: a line. Relationship: points. Distribution: a histogram. Parts of a whole: a pie up to 5 parts, a bar up to 4 [1].
18. Bars start at zero. Lines need not, if this is visible and does not inflate the difference [1].
19. Labels next to lines instead of a legend, up to 10 grid lines [1]. No depth, shadows or second axis.
20. Meaning is not carried by colour alone. One accent, on what the heading is about.

## Checks
| Criterion | How |
|---|---|
| Rows in and out, the difference is explained | code |
| The main figure was obtained a second way | code, or by hand on a sample |
| No `#REF!`, `#DIV/0!`, NaN | recalculate the workbook, then search the file |
| The formula takes the right rows | check 2–3 formulas by hand: no error does not mean correct |
| Figures in the text, table and chart are the same | compare each |
| The chart heading follows from the data | look at the image and read it aloud |
| The chart is clear in greyscale | an image without colour |
| Source and date of the data are given | yes |

## Sources
1. analysisfunction.civilservice.gov.uk, guidance on charts and tables.
2. anthropics/knowledge-work-plugins: validate-data, statistical-analysis (Apache-2.0).
3. anthropics/skills: xlsx (Apache-2.0).
