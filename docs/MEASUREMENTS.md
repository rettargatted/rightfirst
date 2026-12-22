# Measurements

Measured on 22 December 2026 with Claude Code 2.1.355 on macOS. Costs are API prices reported by Claude Code; on a subscription they are usage, not a charge.

**Read this first.** All figures on this page were taken on the private version with Russian prompts that this plugin was made from. The levels, stages and limits are the same, the prompts are a translation, and control in ordinary words was added after the measurements. The English plugin itself has only been through free tests, not through live tasks. Every row is **one run**, and the spread between two runs of the same task was not measured.

## Whole tasks

Plain means Claude Code with the Opus model and no plugin. The judge was a separate Opus model that did not know which result was which; it voted four times on most tasks and twice on the sales report.

| Task | Level | Plain | With the pipeline | Cost | Votes for the pipeline | Score, pipeline : plain |
|---|---|---|---|---|---|---|
| Coffee shop website | 3 | $1.33, 439 s | $1.50, 537 s | +13% | 4 of 4 | 83 : 76 |
| Pomodoro timer page | 3 | $0.82, 193 s | $0.79, 313 s | -4% | 4 of 4 | 86 : 66 |
| Presentation, 6 slides | 4 | $1.21, 178 s | $3.00, 775 s | +148% | 4 of 4 | 85 : 68 |
| Offer letter to a client | 1 | $0.24, 14 s | $0.25, 17 s | +4% | 4 of 4 | 76 : 73 |
| Letter to parents | 1 | $0.44, 15 s | $0.25, 17 s | -43% | 4 of 4 | 71 : 66 |
| Research with sources | 2 | $1.88, 216 s | $0.99, 153 s | -47% | 2 of 4 | 73 : 74 |
| Report from a sales table | 2 | $0.49, 54 s | $0.77, 119 s | +57% | 2 of 2 | 83 : 80 |
| Fixing someone else's code | 2 | $0.39, 49 s | $0.45, 78 s | +15% | not judged | hidden checks 10/10 in both |
| Photo-sorting script | 2 | $0.34, 39 s | $0.84, 148 s | +147% | not judged | see below |

- Three of nine were cheaper, six more expensive, eight slower. There is no steady saving.
- In the sales report both answers were right.
- The plain photo script took pictures out of `.pages` and `.rtfd` documents and separated RAW+JPG pairs. The one made with the pipeline did neither.
- The letters were first run at level 2 and lost: the check made the text more cautious. After that such letters were moved to level 1 with a short rule for texts, and the table shows the runs after the change.
- A habit tracker was measured on a slightly earlier version: $1.07 plain against $0.79, four votes of four. It was not repeated after the last changes, so it is not in the table.

## Do the checks find errors?

Four errors were planted in a finished thing. In three runs the tester found 3, 2 and 3 of them, the checker found all four. So one agent alone does not catch everything.

## Choosing the level

30 of 31 test messages got the expected level, at about $0.005 and 0.7 s each. One expectation was corrected after the run. The wording about the cost of a mistake was changed after that and has not been measured again. `tests/levels.py` checks a small set in English, Spanish and Russian for about $0.10; it has not been run on the current version. The third label ("quicker", "more careful") has been tested only in code, with the model's answers substituted.

The choice of field rules is free and is tested on 144 messages in `tests/fields.py`. The messages were also used while writing the patterns, so expect mistakes on others.

## Not measured

- This English version on live tasks.
- Eleven of the thirteen field sets on real work; only websites and 3D were tried. 3D speed on a real phone.
- A presentation at level 3, level 4 on anything else, several runs of one task, long real chats.
- Real tasks on Linux and Windows.
- Whether people prefer the results: the judge was a model.

## Measure it yourself

`/usage` in Claude Code shows the total use. `taskoutfit status` shows how many tasks ran and what sorting and briefs cost.
