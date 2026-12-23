# Techniques: what helps and what does not

The papers were checked by their abstracts on arXiv on 2026-12-22. Figures hold for the conditions of each paper.

| Situation | Technique |
|---|---|
| Exact format or style matters | 2–5 different examples of one form, one of them a hard case |
| Many stages | numbered steps, each with its own visible result |
| A lot of material | first write out what is needed, then conclude |
| A creative task | have the tool think of several directions, choose by criteria, show one |
| A mistake is expensive | draft, check by named criteria, fix; facts by a source, sums by code |
| Much is unknown | allow up to 3 questions, or a plan first |
| Does not fit in one answer | a chain: the result of a step is the input of the next |

## What studies support
- Models guess unspoken requirements about 41% of the time, and incomplete prompts break more often when the model changes; pouring in everything does not always help either ([2505.13360](https://arxiv.org/abs/2505.13360)).
- More instructions, more losses: at 500 the best models followed 68%, earlier ones were kept more often ([2507.11538](https://arxiv.org/abs/2507.11538)). The main thing goes first.
- A task given in pieces over a conversation is solved worse than one complete prompt, by 39% on average ([2505.06120](https://arxiv.org/abs/2505.06120)). So a repair is a whole new prompt.
- What matters is lost more often in the middle of a long text ([2307.03172](https://arxiv.org/abs/2307.03172)).
- Draft, feedback and revision improve a result ([2303.17651](https://arxiv.org/abs/2303.17651)), but models correct their own reasoning poorly without outside support ([2310.01798](https://arxiv.org/abs/2310.01798)).
- Several candidates and a choice beat one ([2211.01910](https://arxiv.org/abs/2211.01910)); it helps to name the cause of a failure in words and join the strong parts ([2507.19457](https://arxiv.org/abs/2507.19457)).

## What gives little
- "You are a world-class expert" does not make facts more accurate ([2512.05858](https://arxiv.org/abs/2512.05858)). A role is useful for tone or point of view.
- "Think step by step" hardly helps reasoning models ([2506.07142](https://arxiv.org/abs/2506.07142)).
- Tips and threats ([2508.00614](https://arxiv.org/abs/2508.00614)).
- There is no formula for every task ([2503.04818](https://arxiv.org/abs/2503.04818)).
