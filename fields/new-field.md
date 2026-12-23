# A field without ready rules

When: `python3 scripts/fields.py "<request>"` returns nothing, the task is large, and the field has professional norms of its own. A small request does not need this.

## Rules for one time (5–10 minutes)
1. Name the field in one line, and who accepts the work in it: a client, an editor, an engineer, an inspector.
2. Find 3–5 sources and open them, do not stop at search results. Order of trust: a standard or law; documentation by the maker of the tool; a study with figures; a textbook or guide of a recognised organisation; an article by a practitioner. "10 tips" lists are not a source.
3. Write out 8–15 rules. A rule is good if it changes a decision and breaking it can be shown. Strike out "do it well".
4. Where possible, give each one a threshold: a number, yes or no, and how it is checked. Without a threshold a rule stays a working habit; do not invent a number.
5. Separately, 3–5 mistakes that give a beginner away, and what a professional does instead.
6. Work by the rules and go through the table of checks at the end. If a source did not open, mark it "from search results".

Health, law, taxes, money: only official sources of the person's own country, with a date; say in the answer where a specialist is needed.

## Keeping the set (in your own copy of the plugin)
1. `fields/<field>.md`, built like its neighbours: before the work, rules with source numbers, `## Checks` as a table, `## Sources`. Up to 8000 characters, in your own words, no personal paths or data.
2. An entry in `fields.json`: `name`, `file`, `about`, `words` (3–7 patterns), `not` (when the word is there but the field is another).
3. At least 4 phrases in `tests/fields.py`, written the way people write: 3 that fit and 1 that looks similar but does not. `python3 tests/fields.py` shows no errors.
4. Try it on one small real task. Fix or remove a rule that did not help or got in the way.

A profession needs less: a card `professions/<name>.md` built like its neighbours, up to 2500 characters, a line in `professions.json`, one Russian and one English message in `tests/professions.txt`, three methods in `methods/<name>.md` built like the neighbouring files (a title, a comment with word stems, steps up to 700 characters), then `python3 scripts/fields.py --page` and `python3 tests/professions.py`.

## When to update
A rule gets in the way, a threshold is out of date, or a person corrected the result: change the rule at once. Library versions and prices are not written into the sets, they are looked up on the day of work.
