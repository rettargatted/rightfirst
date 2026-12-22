# What was studied, and what was taken

On 22 December 2026 the code, structure and published measurements of the projects below were read, not run. Ideas are retold in our own words; no code was copied. Figures are the authors' own unless said otherwise.

## Taken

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
| Remove a skill that does not beat the plain model | [garrytan/gstack](https://github.com/garrytan/gstack) `7a96b7f`, MIT | four skills instead of dozens |

## Not taken, and why

| Idea | Seen in | Why not |
|---|---|---|
| Check for a skill before every reply | superpowers | costs something on every message, trifles included |
| Very terse answers to save tokens | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) `c5fea1e`, Apache-2.0 | in its own test law and finance tasks took 80–85% more tokens |
| Shortening the output of commands | [rtk-ai/rtk](https://github.com/rtk-ai/rtk) `a73d9bb`, Apache-2.0 and BUSL-1.1; [mksglu/context-mode](https://github.com/mksglu/context-mode) `d1c6a98`, ELv2 | separate programs, and the licences limit reuse |
| Remembering everything in the background | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) `4219dd5` | a program that is always running; here only rules you gave are kept |
| Dozens or hundreds of agents and skills | [wshobson/agents](https://github.com/wshobson/agents) `40d8d5d`, [SuperClaude](https://github.com/SuperClaude-Org/SuperClaude_Framework) `7fa81ae`, ECC | overlapping descriptions take space in every chat and compete with each other |
| A team of reviewers for every change | gstack: found blockers in 10 of 30 changes against 0 of 30, at $2.95 against $1.17 | worth it when a mistake is expensive, so it runs only at level 4 |
| Generating a new team of agents for each project | [revfactory/harness](https://github.com/revfactory/harness) `3d02ed3`, Apache-2.0 | four fixed agents and rules by field cover it with less to maintain |

Also read: [anthropics/skills](https://github.com/anthropics/skills) `c82f95b`, [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `6d9652e`, [trailofbits/skills](https://github.com/trailofbits/skills) `c8b8821`.

If you want one of these whole, install the original: it is better than a retelling. Do not run two that decide how every task is done, they will argue.

## The checked list of skills and connectors

[tools/catalogue.json](../tools/catalogue.json) has 30 entries. For each one we looked at who publishes it, its licence, whether the repository is alive, what access it gets and how you sign in. **The programs themselves were not run or audited.** An entry installs from one of Anthropic's own marketplaces (`claude-plugins-official`, `anthropic-agent-skills`) or is switched on in the connector settings of claude.ai.

- `python3 scripts/tools.py pins` compares the version we looked at with the one the marketplace gives now.
- `python3 scripts/tools.py scan <folder>` looks for dangerous patterns in a downloaded skill. It finds the obvious ones and proves nothing.
- Left out because their access was not checked: Cloudflare, Miro, Hugging Face, Asana, GitLab, Microsoft 365. Look for them in [Claude's directory](https://claude.ai/directory).

## Other agents

Skills use the open [Agent Skills](https://agentskills.io/specification) format. On the same day the documentation of Codex, Cursor, Grok Build, Gemini CLI and GitHub Copilot named `~/.agents/skills` as a folder they read. The exported skills are checked against the format by a test. **They have not been tried inside those programs.**
