# Text, code, websites, automations

Checked against the official page named, 2026-12-22, unless marked otherwise. Put a model's name into a prompt only if the person named it: names age quickly.

## Chat assistants
| Tool | What matters | Source |
|---|---|---|
| Gemini | Direct and exact. Role, format and critical limits first; large material first, the task after it. Answers briefly by default: name the size and depth. One way of separating sections. Ask it to search for fresh facts and to use code for sums | [Prompting strategies](https://aistudio.google.com/docs/prompting-strategies.md) |
| ChatGPT | The task in one line, details, steps if they matter, format, examples, special cases. Name the audience and the way to check. Drop general appeals such as "be extremely careful" | [Best practices](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt) |
| Claude | Clear instructions and the reason for a rule. Different parts in tags `<context>`, `<task>`, `<example>`. Long documents on top, the question below; ask for the important quotes first. Say what to do, not only what to avoid. Ask for grounds, not for the course of thought | [Best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| Perplexity | The first phrase becomes the search query: exact subject, country, period. One topic per prompt. Allow "not found" and ask to mark near matches. Links inside the text may be distorted: check them against the source list | [Prompt guide](https://docs.perplexity.ai/docs/agent-api/prompt-guide.md) |

## Coding agents
The prompt answers six questions: what to do; what exists and where; how it should work, errors and empty states included; what not to touch; when to stop and ask; what proves it is ready. A run, a test and a screenshot are better than "make sure it works".

| Agent | What matters | Source |
|---|---|---|
| Claude Code | File, symptom, what "fixed" means, a check it can run. A raw idea: let it interview you first. Do not repeat the rules from CLAUDE.md | [Best practices](https://code.claude.com/docs/en/best-practices.md) |
| Codex | Goal, Context, Constraints, Done when. Start hard work with `/plan`. Lasting rules live in AGENTS.md | [Best practices](https://developers.openai.com/codex/learn/best-practices.md) |
| Cursor | Start hard work in Plan Mode. If it went astray, refine the plan and run again instead of patching | [Agent best practices](https://cursor.com/blog/agent-best-practices) |
| GitHub Copilot | The general task, then exact requirements, an example of input and output. Split large work | [Prompt engineering](https://docs.github.com/en/copilot/concepts/prompting/prompt-engineering) |

## Website builders
Who uses it, when, and what they should do; the first screen; sections in order with real text; look; states of buttons and forms; phone; what not to do. For a first version one user and one main action.

| Tool | What matters | Source |
|---|---|---|
| Lovable | Product, audience, reason, main action first; then part by part. Name the look in words. In edits say what stays | [Prompting](https://docs.lovable.dev/prompting/prompting-one.md) |
| v0 | What is built (screens, data, actions), who uses it and when, limits and taste | [How to prompt v0](https://vercel.com/blog/how-to-prompt-v0) |
| Bolt | Stack and structure first, then details. Small exact steps, what not to touch | [Prompt effectively](https://support.bolt.new/best-practices/prompting-effectively.md) |
| Google Stitch | Designs screens. Three layers: structure, mood, content. One edit at a time | [llms.txt](https://stitch.google.com/llms.txt) |

## Automations
"When [event] in [service], find or check [condition], then [action] in [service]." Add which field goes where and what happens with an empty field, a repeat and an error. The person connects accounts and keys. Letters, payments and deletion wait for manual approval.

| Tool | What matters | Source |
|---|---|---|
| Make (Maia) | Goal, steps and apps, briefly; a long prompt hurts. Test with Run once | [Maia](https://help.make.com/maia-by-make-best-practices) |
| Zapier (Copilot) | "When X happens in A, find Y, then do Z." Accounts and Publish are the person's | [Copilot](https://help.zapier.com/hc/en-us/articles/15703650952077) |
| n8n | The goal in plain words, then check the nodes and access. Each message spends a credit | [AI Workflow Builder](https://docs.n8n.io/advanced-ai/ai-workflow-builder.md) |

## Any other tool
Find its official page about prompts. If there is none, use the general frame without special parameters and say under "Not checked" that its rules are not confirmed.
