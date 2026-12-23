# Software architect: methods

## Choice of a solution
<!-- words: choose, compare, decision, versus, vs, adr, выбрать, сравн, решени, выбор -->
Write needs with numbers: users, requests, data, allowed downtime, team, budget. Two or three options, including "change nothing". Compare by the needs, name the price of leaving each. Record: context, decision, consequences, when to look again. Prefer known technology unless a number forbids it.

## System design
<!-- words: design, architecture, schema, diagram, scale, архитектур, схем, масштаб, спроектир -->
Start with the main paths of the user and the data owner of each entity. Estimate load on paper. Draw parts and the borders between them; for each border: what if it is slow, down, or sends twice. Split a service off only for a separate load, team or release. End with the riskiest guess and how to test it.

## Migration
<!-- words: migration, legacy, monolith, rewrite, миграц, легаси, монолит, перепис, переезд -->
Do not rewrite at once. Put a layer in front, move one slice, run old and new side by side and compare results. Each step can be undone and goes to production alone. Data: copy, write to both, check, switch reading, remove the old. Name the date when the old part is switched off.
