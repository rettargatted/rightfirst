---
name: plan-big-job
description: Plans a big job and keeps its state in files so that it survives a new chat. Use for a new project or a large feature with unclear requirements, for work that will take several chats, or when the person says "make a plan", "составь план", "continue the project". Not for small edits, questions or a task that fits in one answer.
---
# Plan

The point: any new chat, or another agent, can go on from the files alone.

1. **Understand.** Read what already exists. Say the goal back in one or two sentences: for whom, what they will be able to do, how we will see that it worked. Up to three questions, only those whose answer changes what is made; decide the rest and write it down as a decision.
2. **Choose the way.** Two or three really different ways, with the price of each, and one recommended. One obvious way: say so and go on.
3. **Cut it.** What the first usable version needs, and a list "not now". The first version must be usable on its own.
4. **Write `PLAN.md`** in the project folder, up to one page:
   - Goal and how success is seen
   - Decisions: what, why, what was rejected
   - Steps: each ends in something that can be opened or run, names its files and its check. A step fits in one chat. The riskiest unknown comes first
   - Limits: what is not done and what must not be touched
   - State: done, now, next, stuck on what
5. **Show the person** the goal, the way and the steps in a few lines. Wait for a yes only if work is expensive or hard to undo; otherwise start.
6. **Work step by step.** After each step run its check, then update State. A step is done when its check was seen to pass. If a discovery changes the plan, change the file first.
7. **At the end of a chat** State is enough to continue: what works, what does not, the next action, how to run it. Then a new chat is cheaper than a long one: advise it.
8. **After the job** keep what was learned: a rule about the person's taste goes to their corrections, a rule about the project into its own CLAUDE.md or README, with their consent. A mechanical mistake is better prevented by a test than by one more rule.

If the person already has a planning tool or a plan file in another form, continue in theirs.
