# Measurements and limits of testing

Measured on 22 December 2026 with Claude Code 2.1.355 on macOS. Costs are API prices reported by Claude Code; on a subscription they are usage, not a charge.

**Scope.** Unless stated otherwise, the figures were taken on the private version with Russian prompts that this plugin was made from. The levels, stages and limits are the same, the prompts are a translation, and control in ordinary words was added after the measurements. The English plugin itself has been through two live tasks, described below. Every row is **one run**, and the spread between two runs of the same task was not measured.

**About cost.** This paragraph and the tables below describe versions up to 0.6.1; for the present version see [Cost since 0.8.0](#cost-since-080). Standing rules and descriptions add roughly 1,500 tokens to each chat, choosing the level costs about half a cent per message, and checked jobs usually take longer. In the table three of nine tasks came out cheaper and six dearer.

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

On 23 December 2026 six wrong figures were planted in a finished report. The checker found all six in both runs on each of three models: Haiku at about $0.014 a check, Sonnet at $0.10 and Opus at $0.35. The checker therefore runs on Haiku.

## Cost since 0.8.0

Since version 0.8.0 taskoutfit chooses the model in a Claude Code chat on Opus, since 0.9.0 also in a chat on Fable or Sonnet: [who answers what](HOW-IT-WORKS.md#which-model-answers).

**Chat on Opus.** Measured on 23 December 2026 in Claude Code, one new chat with one request; ordinary requests once, important ones twice. The figures for plain Opus are those of the next section.

| Task | Level | Answered by | Opus, plain | With taskoutfit 0.8.0 |
|---|---|---|---|---|
| A question about networks | 0 | Sonnet | $0.120 | $0.066, 45% less |
| A file-sorting script | 1 | Sonnet | $0.171 | $0.081, 53% less |
| A lesson plan | 1 | Sonnet | $0.232 | $0.090, 61% less |
| A report for investors from a table with errors | 2 | Opus | $0.270 | $0.309, 14% more |
| A contract review | 2 | Opus | $0.376 | $0.415, 10% more |

- The saving comes from the less expensive model. Its texts can be weaker: see the lesson plan under Quality below.
- An important request costs more than plain Opus, because a check follows the work.
- Changing the model inside a chat was tried in three chats of three messages, two continued in one process and one resumed. In two of them the model changed, and Sonnet and Opus continued each other's work without errors. In the third the first message, a small function with the words "think it through", was rated important and went to Opus.
- Not measured: the total for a long chat. When a chat goes up to Opus, Opus reads it from the start, so in a long chat with a late important request the saving is smaller or absent.

**Chat on Sonnet.** The same question about networks, two runs of each, version 0.9.0: plain Sonnet $0.060 and $0.059, with taskoutfit $0.011 and $0.007, 82 to 88% less, because Haiku answered. Three further simple questions with a known answer (a price before a discount, a day of the week, 9.11 against 9.9) were answered correctly by Haiku; this is not a measurement of quality. A question about medicines and one about eviction went to Sonnet. Other requests stay on Sonnet and are not less expensive than without taskoutfit.

**Chat on Fable.** The question and the script were answered by Sonnet for $0.071 and $0.092; in one chat of three messages Sonnet answered the first and Opus the important second and the third. There is no comparison with plain Fable: on the account used for the test Fable requires usage credits, which were off. For the same reason no request that goes to Fable itself was run; only the automatic tests cover it.

<a id="cost-since-070"></a>

## Cost in 0.7.0

In version 0.7.0 the model was not changed. Since that version an ordinary task receives one short instruction to work in few steps, and an important task receives rules and one independent check. Measured on 23 December 2026 in Claude Code with the English version. The figures are API prices for one new chat with one request.

| Task | Level | Opus, plain | Opus with taskoutfit | Sonnet with taskoutfit, against plain Opus |
|---|---|---|---|---|
| A question about networks | 0 | $0.120 | $0.131, 10% more | $0.068, 43% less |
| A file-sorting script | 1 | $0.171 | $0.191, 12% more | $0.085, 50% less |
| A lesson plan | 1 | $0.232 | $0.229, 1% less | $0.092, 61% less |
| A report for investors from a table with errors | 2 | $0.270 | $0.309, 14% more | $0.173, 36% less |
| A contract review | 2 | $0.376 | $0.449, 19% more | $0.165, 56% less |

Ordinary tasks were run twice in each variant (the question once with Sonnet), the last two tasks once.

- **On the same model taskoutfit does not reduce usage.** About one cent of the difference is added once per chat, not per message.
- The saving in the last column comes from the less expensive model, not from the checks. Sonnet without taskoutfit is less expensive still: about $0.14 for the report and $0.17 for the contract in two runs of each.
- For this reason taskoutfit chooses the model itself since 0.8.0.

**Quality.** The contract contained 26 planted problems and the report required 12 points, such as repeated rows, test orders and a total ten times too high.

| Variant | Problems found in the contract | Points met in the report | Length of the contract review |
|---|---|---|---|
| Opus, plain | 26, 26 of 26 | 12, 12 of 12 | about 3,300 words |
| Opus with taskoutfit | 26, 26, 26 | 11, 12, 12 | about 2,700 words |
| Sonnet, plain | 26, 26 | 12, 12 | about 2,700 words |
| Sonnet with taskoutfit | 26, 25, 24 | 12, 12, 12 | about 1,900 words |

- In these two tasks the check produced no advantage: a current model found nearly everything unaided.
- The lesson plan made by Sonnet with taskoutfit was rated 76 against 83 for plain Opus, four blind votes of four for Opus. With Opus in both variants the ratings were equal, 78 : 78.

**A large task.** A study timer page at level 3, one run of each variant, two blind votes per pair.

| Pair | Cost | Score |
|---|---|---|
| Opus with taskoutfit : Opus, plain | $0.80 : $0.41 | 79 : 72 |
| Sonnet with taskoutfit : Opus, plain | $0.71 : $0.41 | 78 : 74 |
| Sonnet with taskoutfit : Sonnet, plain | $0.71 : $0.12 | 84 : 63 |

All six votes were for taskoutfit. The judge named protection against an accidental skip, undo, several open tabs and a history of sessions. The pages were busier and cost about twice as much as with plain Opus. These runs, and some of the runs in the quality table, preceded a last change to one sentence of the instruction.

An earlier draft of this section compared a chat that starts at once with one in which the plugin pauses for its choice of level. The pause alone changes what the prompt cache holds, so the plain variant now contains an equal pause.

## Choosing the level

30 of 31 test messages got the expected level, at about $0.005 and 0.7 s each. One expectation was corrected after the run. The wording about the cost of a mistake was changed after that and has not been measured again. `tests/levels.py` checks a small set in English, Spanish and Russian for about $0.10. The third label ("quicker", "more careful") has been tested only in code, with the model's answers substituted.

`tests/levels.py` was run on version 0.4.0: all 16 answers were as expected, at $0.125. The choice of level was not changed in 0.5.0.

For 0.7.0 the set was extended to 32 messages, including replies to a finished result, and the wording about money and about faulty results was made more exact. The first runs showed errors on an invoice, a claim to a landlord and the deletion of files; after the corrections all 32 answers were as expected in the last run, at $0.099. Single answers can differ between runs. The messages were used for the corrections, so the result does not predict the result on others.

## Choosing the professional rules

The choice by wording uses no model. It is tested on 144 messages in `tests/fields.py` and 427 in `tests/professions.py`; 80 of these also check the method. These messages were also used while writing the patterns, so the result on them does not predict the result on others.

A separate set of 30 requests was therefore written without reference to the patterns and run through the complete choice, wording and model together. The first run gave the expected card in 22 of 30. After corrections it gave 26 of 30; this second figure is no longer from unseen requests. Two of the four differences were acceptable alternatives, two were errors.

For version 0.5.0 two further sets of 50 new requests were run through the wording alone, without the model. Both the profession and the method were right in 19 of 50 and 22 of 50; in most other cases nothing was selected. The wording was then extended, and the same requests gave 39 and 42; these figures are no longer from unseen requests. When the wording selects nothing, the model that sets the level may name the card. That second step was not measured again on these requests.

## Size of the professional rules

A card with one method adds 1,226 characters to a request on average and 1,478 at most, measured over all 426 methods: about 300 tokens at four characters per token. In version 0.4.0 the card was a separate file that the agent had to open. The effect on the total use of a task was not measured.

## Command guard, shorter output and continuation

The guard was run over 6,772 commands from real chats on one computer. It would have held 13 of them, with 0.16 ms per command on average and 16 ms at most; starting the hook takes about 0.07 s for each command. How many of the dangerous commands of other people it recognises was not measured.

The shortening found nothing to shorten in the same 6,772 commands, because their output was already short or had been cut by the author of the command. **No saving is therefore claimed.** It helps where long test and build logs are common.

Live runs in Claude Code on Haiku: a forced push was held before it ran; the output of 300 passed tests was shortened, and showed that lines of Python's `unittest` were not recognised, which was then corrected; a command that is not a test runner kept its full output; a second chat in the same folder went on where the first had stopped. In Copilot CLI, with a stand-in for the model, the forced push was refused as well.

## Not measured and not tested

- The guard, the choice of the model, shorter output and continuation in other programs with a real model. Only the guard was tried in a program itself, Copilot CLI; the rest is simulated in `tests/plugins.py`.
- Moving from another plugin on a real installation: the order of commands, the return and the refusals were tested with a stand-in for `claude`. The tables in [SWITCHING.md](SWITCHING.md) compare descriptions and files, not results.

- The message that asks an AI to install taskoutfit in programs other than Claude Code. In Claude Code it was run on Sonnet in a separate profile: the plugin was installed, set up and reported. A chat without tools was run on Haiku: it said that nothing could be installed and went on by the rules. In both the program was allowed to run the commands beforehand or had none; ChatGPT and Gemini on their websites were not tried.
- This English version on more than eight kinds of live tasks.
- The first setup as a live conversation: its commands were tested, the talk was not. The installer in a terminal was gone through by a script that answered its questions.
- The plugins for other programs with a real model. Copilot CLI, Codex 0.179.0, Gemini CLI 0.74.1 and OpenCode 1.19.6 were started with the plugin installed and a local stand-in in place of the model. In each the rules and the card arrived; in Copilot, Codex and Gemini CLI the unchecked answer was returned once. In Codex the approval of hooks was bypassed for the test. This found an error in the Gemini CLI plugin (no card and no return for the first message), corrected in 0.6.1. Cursor, Qwen Code, Factory Droid, Antigravity and VS Code were not started; their documented events are simulated in `tests/plugins.py`.
- The choice of the model in the windows of Claude Code: only `claude -p` was tried, which draws no status line and no note.
- The team files in a real company.
- The skills and connectors from the checked list: pages, licences and access were read, the programs were not run.
- The effect of the 142 profession cards and 426 methods on the quality of real work. Their structure and selection were tested, and the sources of the cards; neither was reviewed by practitioners of each profession.
- The open skill sets listed by profession: they were read, and each installation command was run once in a separate profile without an error; the skills themselves were not used. Their constant load is an estimate.
- Improving existing settings as a live conversation. The commands, refusals and return were tested automatically.
- Eleven of the thirteen detailed standards on real work; only websites and 3D were tried. 3D speed on a real phone.
- A presentation at level 3, level 4 on anything else, several runs of one task, long real chats.
- Real tasks on Linux; anything on Windows, where it should work through WSL.
- Whether people prefer the results: the judge was a model.

## Measure it yourself

`/usage` in Claude Code shows the total use. `taskoutfit status` shows how many tasks ran and what sorting and briefs cost.
