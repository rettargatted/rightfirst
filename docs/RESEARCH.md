# Research: projects studied and decisions

22 December 2026. The code, documentation and discussions of the projects people use most were read, not run. Stars are of that day. Ideas are retold in our own words; no code was copied.

## Why people leave tools like this

The most discussed complaints in the issue trackers of the leaders, and the answer to each one here.

| Complaint | Where | What we did |
|---|---|---|
| It asks and asks, even when the task is clear | superpowers [#2530](https://github.com/obra/superpowers/issues/2530), Claude-Code-Game-Studios [#29](https://github.com/Donchitos/Claude-Code-Game-Studios/issues/29) | a clear request gets no questions; a vague one at most three, and only if the answer changes the result |
| A small change takes hours of planning | superpowers [#743](https://github.com/obra/superpowers/issues/743), [#895](https://github.com/obra/superpowers/issues/895) | five levels of care: a question or a trifle gets nothing extra |
| No middle between "quick" and "everything" | GSD [#317](https://github.com/gsd-build/get-shit-done/issues/317) | levels 1 and 2 are that middle |
| No way to uninstall | gstack [#273](https://github.com/garrytan/gstack/issues/273), ui-ux-pro-max [#304](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/304), SuperClaude [#485](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/485) | one command shows and removes everything; a test compares the person's files before and after |
| It leaves files everywhere, and the "off" setting did nothing | claude-mem [#609](https://github.com/thedotmack/claude-mem/issues/609), [#641](https://github.com/thedotmack/claude-mem/issues/641) | one folder of its own; a test covers switching off |
| An update wipes my changes | agent-os [#50](https://github.com/buildermethods/agent-os/issues/50) | your text stays outside our block, and a file you edited is not overwritten |
| I want to switch a skill off without deleting it | vercel-labs/skills [#634](https://github.com/vercel-labs/skills/issues/634) | "taskoutfit off memory", and "on" to bring it back |
| Pin versions, the same setup on every computer | vercel-labs/skills [#283](https://github.com/vercel-labs/skills/issues/283), [#549](https://github.com/vercel-labs/skills/issues/549) | settings files for a team with an exact commit |
| Dozens of skills I do not need | ECC [#306](https://github.com/affaan-m/ECC/issues/306), wshobson/agents [#93](https://github.com/wshobson/agents/issues/93) | five skills; a profession card is opened only when the task requires it |
| Installation is broken or described in contradicting ways | SuperClaude [#270](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/270), ECC [#90](https://github.com/affaan-m/ECC/issues/90) | one line for Claude Code, one installer for the rest; the installer is covered by tests |
| It does not support my tool | the most frequent request almost everywhere | six programs, each marked "checked" or "experimental" |

What people thank for: a finished result, not a set of parts. The warmest messages in [career-ops](https://github.com/santifer/career-ops) are "I got hired".

## The leaders by field

| Field | Projects (thousands of stars) | Worth learning |
|---|---|---|
| Development | [mattpocock/skills](https://github.com/mattpocock/skills) (355), [superpowers](https://github.com/obra/superpowers) (342), [ECC](https://github.com/affaan-m/ECC) (327), [spec-kit](https://github.com/github/spec-kit) (157), [gstack](https://github.com/garrytan/gstack) (145) | questions in one round, each with a suggested answer; proof before "done" |
| Websites and design | ui-ux-pro-max (167), taste-skill (132), hallmark (72), unslop (33), huashu-design (33) | a direction chosen for this brief, screenshots at phone and computer width before finishing |
| Texts | humanizer (84) | a list of signs of machine writing |
| Careers | career-ops (90), ai-job-search (77) | one clear outcome, shown first |
| Marketing | marketingskills (68) | narrow skills by task |
| Science and data | K-Dense scientific skills (61) | sources and methods named |
| Games | Claude-Code-Game-Studios (44), awesome-gamedev (17), godogen (8) | run the game, do not only read the code |
| Memory | claude-mem (124) | keep corrections; here without a background program |

A project of one field goes deeper in that field than ours. taskoutfit is for people who do different things and do not want to assemble, compare and maintain a collection. If you need one field to the full, take its leader and switch off the matching part here.

## Ideas taken

| Idea | Seen in | Where it is here |
|---|---|---|
| Claim, then proof: "done" needs something you saw | [obra/superpowers](https://github.com/obra/superpowers) `522986d`, MIT | standing rules, `full-check` |
| The smallest complete change, look for what exists first | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) `c018488`, MIT. On the author's 39 tasks: 53% less code, 26% lower cost, the same share of passed checks | standing rules |
| Reviewers who have not seen the conversation find more gaps | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) `480828a` | the checking agents, `full-check` |
| Goal, decisions and test results of a long job live in files | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) `c4f7d19` | `plan` |
| Look for a missing skill by reputation, never install without a yes | [vercel-labs/skills](https://github.com/vercel-labs/skills) `248fea6`, MIT | the checked list |
| A recommender only reads and proposes | `claude-code-setup` in [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) `c9308d8` | first setup |
| A quick search for dangerous patterns before a skill is trusted | [tigerless-labs/autoharness](https://github.com/tigerless-labs/autoharness) `bb2273b`, MIT | `tools.py scan`, with our own patterns |
| Keep what was learned from a mistake; a mechanical mistake becomes an automatic check | [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) `624c2b9`, MIT; [mattpocock/skills](https://github.com/mattpocock/skills) `6634aff`, MIT | saved corrections |
| A small part that is always loaded, the rest on demand | [affaan-m/ECC](https://github.com/affaan-m/ECC) `40de59a`, MIT, 329 skills | short standing rules, everything else in files |
| Remove a skill that does not beat the plain model | [garrytan/gstack](https://github.com/garrytan/gstack) `7a96b7f`, MIT | five skills instead of dozens |

## Second review, for version 0.4.0

The question of this review: how to cover far more professions without becoming hard to use, and how to improve settings a person already has.

| Project (thousands of stars) | Observation | Decision here |
|---|---|---|
| pm-claude-skills (1.7) | 1,868 skills, each with required inputs and outputs; the number itself becomes the difficulty | cards instead of skills: nothing to choose, nothing listed in the chat |
| agency-agents (177) | roles by personality; the most requested item is a benchmark (#11) | no personas: rules, checks with a threshold, sources |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (38) | office roles as separate plugins | one installation for all groups |
| gentle-ai (10) | closest in purpose; about 15,600 tokens always loaded (#5349) | standing text of 9,500 characters at most; cards are read on demand |
| [ponytail](https://github.com/DietrichGebert/ponytail) (218), impeccable (130) | one-line installation at the top, a comparison, measured figures; failed installation is a leading complaint | the order of the main page, and an installation test before each release |
| one-skill-to-rule-them-all (4) | proposes changes to skills, a person approves them | `improve`: difference, approval, return |
| [autoharness](https://github.com/tigerless-labs/autoharness) (8.7) | merges and removes learned rules, changes only its own files | the record of changes, and refusal to overwrite later edits |
| [harness](https://github.com/revfactory/harness) (9.5) | review first, changes afterwards | `improve.py look` changes nothing |
| agentic-awesome-skills (54) | "usage confusing" (#91) | one command to install, ordinary words afterwards |
| i-have-adhd (67) | users ask for measurements | [measurements](MEASUREMENTS.md), with untested parts named |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (126) | a request for a learning phase (#15) | saved corrections |

## Third review, for version 0.5.0

The question of this review: how to give each profession its own skills without paying for all of them in every chat. Sixteen open collections were downloaded and read. A program that supports skills loads the name and description of every installed skill into every chat, whether or not the task needs them. That constant load was estimated for each set as characters divided by four.

| Collection (thousands of stars) | Skills | Observation | Decision here |
|---|---|---|---|
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) `cda82fc` (38.5), Apache-2.0 | 4 to 44 in a set | one set takes about 250 to 8,700 tokens in every chat | listed by profession, with that figure |
| [anthropics/financial-services](https://github.com/anthropics/financial-services) `18162e3` (42), [claude-for-legal](https://github.com/anthropics/claude-for-legal) `4a6c651` (10.3), Apache-2.0 | 3 to 20 in a set | deep procedures for one office role | listed for those roles |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) `52e78c7` (67.9), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `702dac3` (126), MIT | 53 and 26 | strong for daily work in one field; about 4,700 and 2,600 tokens in every chat | listed for those fields |
| [GarethManning/claude-education-skills](https://github.com/GarethManning/claude-education-skills) `17b648e` (1.2), CC BY-SA 4.0 | 8 to 20 in a set | methods of teaching with named sources | listed; nothing copied |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` (61), MIT | 177 | about 17,200 tokens in every chat if installed whole | not listed: single skills should be chosen by hand |
| alirezarezvani/claude-skills (31.5), mohitagw15856/pm-claude-skills (1.7) | 502 and 4,256 | the size itself makes the choice hard | not listed |
| anthropics/healthcare, anthropics/life-sciences | 11 and others | no licence is stated | not listed |

From these came the form of the built-in methods: a typical task, the order of steps, what to ask first, what the result must contain. The texts are our own. Unlike skills, methods are not announced to the model in advance: a program selects one by the words of the request, so 426 methods take no space until one is needed.

The official advice for [CLAUDE.md](https://code.claude.com/docs/en/memory) (under 200 lines, specific and verifiable instructions, no contradictions, procedures in skills) is the basis of the review in `improve`.

## Fourth review, for version 0.10.0

The question of this review: what do people use every day in the most popular projects, and what would they miss after moving here? The descriptions and files of the projects below were read on 2026-12-23. Their own figures are quoted as theirs; we did not repeat them.

| Project | What people use it for | Decision here |
|---|---|---|
| [superpowers](https://github.com/obra/superpowers) | design, plan, test first, review, in that order | the methods *Test first* and the cards for developers and code reviewers |
| [gstack](https://github.com/garrytan/gstack) | a guard of destructive commands, a limit to one folder, review, release | the guard, `taskoutfit only <folder>`, a card for release managers |
| [rtk](https://github.com/rtk-ai/rtk), [headroom](https://github.com/headroomlabs-ai/headroom), [context-mode](https://github.com/mksglu/context-mode) | shorter output of commands | our own, narrower version: only tests, builds and installers, with the full text kept. Less output is not the same share of less cost |
| [claude-mem](https://github.com/thedotmack/claude-mem), [planning-with-files](https://github.com/OthmanAdi/planning-with-files) | going on in the next chat | a note of the last request and answer, without a model or a background program |
| [ccusage](https://github.com/ryoppippi/ccusage) | a report on use | `taskoutfit usage`; ccusage covers more programs |
| [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | the choice of the model, work until it is verified | present since 0.8.0; extended to Gemini CLI and OpenCode |
| [ponytail](https://github.com/DietrichGebert/ponytail), [impeccable](https://github.com/pbakaus/impeccable), [humanizer](https://github.com/blader/humanizer), [caveman](https://github.com/JuliusBrussee/caveman) | simple code, design, natural text, short answers | covered by the standards; the narrow commands are listed as missing |
| [task-master](https://github.com/eyaltoledano/claude-task-master), [BMAD](https://github.com/bmad-code-org/BMAD-METHOD), [spec-kit](https://github.com/github/spec-kit) | a specification and tasks before large projects | the brief and the planner; no separate keys or process |

For twelve of these projects [SWITCHING.md](SWITCHING.md) lists function by function what replaces what and what is missing. All code and texts here are our own.

## Not taken, and why

| Idea | Seen in | Why not |
|---|---|---|
| Check for a skill before every reply | superpowers | costs something on every message, trifles included |
| Very terse answers to save tokens | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) `c5fea1e`, Apache-2.0 | in its own test law and finance tasks took 80–85% more tokens |
| Shortening the output of all commands | [rtk-ai/rtk](https://github.com/rtk-ai/rtk) `a73d9bb`, Apache-2.0 and BUSL-1.1; [mksglu/context-mode](https://github.com/mksglu/context-mode) `d1c6a98`, ELv2 | separate programs, and the licences limit reuse. Since 0.10.0 our own code does it for tests, builds and installers only |
| Remembering everything in the background | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) `4219dd5` | a program that is always running; here only rules you gave are kept |
| Dozens or hundreds of agents and skills | [wshobson/agents](https://github.com/wshobson/agents) `40d8d5d`, [SuperClaude](https://github.com/SuperClaude-Org/SuperClaude_Framework) `7fa81ae`, ECC | overlapping descriptions take space in every chat and compete with each other |
| A team of reviewers for every change | gstack: found blockers in 10 of 30 changes against 0 of 30, at $2.95 against $1.17 | worth it when a mistake is expensive, so it runs only at level 4 |
| Generating a new team of agents for each project | [revfactory/harness](https://github.com/revfactory/harness) `3d02ed3`, Apache-2.0 | four fixed agents and rules by field cover it with less to maintain |

Also read: [anthropics/skills](https://github.com/anthropics/skills) `c82f95b`, [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `6d9652e`, [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821`.

If you want one of these whole, install the original: it is better than a retelling. Do not run two that decide how every task is done, they will argue.

## The checked list of skills and connectors

[tools/catalogue.json](../tools/catalogue.json) has 30 entries. For each one we looked at who publishes it, its licence, whether the repository is alive, what access it gets and how you sign in. **The programs themselves were not run or audited.** An entry installs from one of Anthropic's own marketplaces (`claude-plugins-official`, `anthropic-agent-skills`) or is switched on in the connector settings of claude.ai.

- `python3 scripts/tools.py packs "<profession>"` shows the built-in methods and the open skill sets for a profession, from [tools/packs.json](../tools/packs.json).
- `python3 scripts/tools.py pins` compares the version we looked at with the one the marketplace gives now.
- `python3 scripts/tools.py scan <folder>` looks for dangerous patterns in a downloaded skill. It finds the obvious ones and proves nothing.
- Left out because their access was not checked: Cloudflare, Miro, Hugging Face, Asana, GitLab, Microsoft 365. Look for them in [Claude's directory](https://claude.ai/directory).

## Other AI programs

Where each one looks for rules and skills was taken from its official documentation the same day: see [In other AI programs](HOW-IT-WORKS.md#in-other-ai-programs). Copilot CLI was checked in the program itself; the others were not started.
