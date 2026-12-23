# Measurements and limits of testing

Measured on 22 December 2026 with Claude Code 2.1.355 on macOS. Costs are API prices reported by Claude Code; on a subscription they are usage, not a charge.

**Scope.** Unless stated otherwise, the figures were taken on the private version with Russian prompts that this plugin was made from. The levels, stages and limits are the same, the prompts are a translation, and control in ordinary words was added after the measurements. The English plugin itself has been through two live tasks, described below. Every row is **one run**, and the spread between two runs of the same task was not measured.

**About cost.** Standing rules and descriptions add roughly 1,500 tokens to each chat, choosing the level costs about half a cent per message, and checked jobs usually take longer. In the table three of nine tasks came out cheaper and six dearer.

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

## Two tasks with the English version

Measured on 22 December 2026 with version 0.6.0: Claude Code with the Opus model, one run of each variant, four blind votes by a separate Opus model with the order of the two results alternated.

| Task | Level | Plain | With taskoutfit | Cost | Votes for taskoutfit | Score, taskoutfit : plain |
|---|---|---|---|---|---|---|
| Overdue receivables report from a table of invoices | 2 | $0.31, 44 s | $0.60, 101 s | +90% | 3 of 4 | 80.5 : 77.5 |
| Lesson plan on fractions | 1 | $0.20, 39 s | $0.26, 47 s | +29% | 3 of 4 | 80.8 : 79.5 |

- Two tasks do not establish an advantage: the differences in score are within the spread between votes.
- In the report both variants had the right totals and handled the repeated invoice, the impossible date and the credit. The variant with taskoutfit contained a wrong percentage (57% for 56%), omitted two old invoices from the call list and did not mention a merged customer name; its own check found all three. The run had no permission to change the finished file, so the corrections went into a copy and the answer asked for permission to replace the file. The judge saw the version **before** the corrections. The recording on the main page shows this run.
- The lesson plan received the card of a language teacher because the request mentioned pupils learning English. The wording was corrected in 0.6.1; the task was not repeated.

## Do the checks find errors?

Four errors were planted in a finished thing. In three runs the tester found 3, 2 and 3 of them, the checker found all four. So one agent alone does not catch everything.

## Choosing the level

30 of 31 test messages got the expected level, at about $0.005 and 0.7 s each. One expectation was corrected after the run. The wording about the cost of a mistake was changed after that and has not been measured again. `tests/levels.py` checks a small set in English, Spanish and Russian for about $0.10. The third label ("quicker", "more careful") has been tested only in code, with the model's answers substituted.

`tests/levels.py` was run on version 0.4.0: all 16 answers were as expected, at $0.125. The choice of level was not changed in 0.5.0.

## Choosing the professional rules

The choice by wording uses no model. It is tested on 144 messages in `tests/fields.py` and 427 in `tests/professions.py`; 80 of these also check the method. These messages were also used while writing the patterns, so the result on them does not predict the result on others.

A separate set of 30 requests was therefore written without reference to the patterns and run through the complete choice, wording and model together. The first run gave the expected card in 22 of 30. After corrections it gave 26 of 30; this second figure is no longer from unseen requests. Two of the four differences were acceptable alternatives, two were errors.

For version 0.5.0 two further sets of 50 new requests were run through the wording alone, without the model. Both the profession and the method were right in 19 of 50 and 22 of 50; in most other cases nothing was selected. The wording was then extended, and the same requests gave 39 and 42; these figures are no longer from unseen requests. When the wording selects nothing, the model that sets the level may name the card. That second step was not measured again on these requests.

## Size of the professional rules

A card with one method adds 1,223 characters to a request on average and 1,430 at most, measured over all 417 methods: about 300 tokens at four characters per token. In version 0.4.0 the card was a separate file that the agent had to open. The effect on the total use of a task was not measured.

## Not measured and not tested

- This English version on more than two live tasks.
- The first setup as a live conversation: its commands were tested, the talk was not. The installer in a terminal was gone through by a script that answered its questions.
- The plugins for other programs with a real model. Copilot CLI, Codex 0.179.0, Gemini CLI 0.74.1 and OpenCode 1.19.6 were started with the plugin installed and a local stand-in in place of the model. In each the rules and the card arrived; in Copilot, Codex and Gemini CLI the unchecked answer was returned once. In Codex the approval of hooks was bypassed for the test. This found an error in the Gemini CLI plugin (no card and no return for the first message), corrected in 0.6.1. Cursor, Qwen Code, Factory Droid, Antigravity and VS Code were not started; their documented events are simulated in `tests/plugins.py`.
- The team files in a real company.
- The skills and connectors from the checked list: pages, licences and access were read, the programs were not run.
- The effect of the 139 profession cards and 417 methods on the quality of real work. Their structure and selection were tested, and the sources of the cards; neither was reviewed by practitioners of each profession.
- The open skill sets listed by profession: they were read, and each installation command was run once in a separate profile without an error; the skills themselves were not used. Their constant load is an estimate.
- Improving existing settings as a live conversation. The commands, refusals and return were tested automatically.
- Eleven of the thirteen detailed standards on real work; only websites and 3D were tried. 3D speed on a real phone.
- A presentation at level 3, level 4 on anything else, several runs of one task, long real chats.
- Real tasks on Linux; anything on Windows, where it should work through WSL.
- Whether people prefer the results: the judge was a model.

## Measure it yourself

`/usage` in Claude Code shows the total use. `taskoutfit status` shows how many tasks ran and what sorting and briefs cost.
