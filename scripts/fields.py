#!/usr/bin/env python3
"""Picks the professional rules that fit a message by its words. No network, no model.

python3 fields.py "make a landing page with 3D"   names and paths: up to two sets and one profession card
python3 fields.py --list                          all sets and cards
python3 fields.py --page                          rewrites docs/PROFESSIONS.md after a card changed
Nothing fits: no output, exit code 1."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "fields"
INDEX = json.loads((HERE / "fields.json").read_text(encoding="utf-8"))
FIELDS = INDEX["fields"]
PROFESSIONS = [{**p, "file": f"professions/{p['name']}.md"}
               for p in json.loads((HERE / "professions.json").read_text(encoding="utf-8"))["professions"]]
BUILT = {"websites", "3d", "apps", "code"}


def plain(message):
    return message[:4000].strip().lower().replace("ё", "е")


def profession(message):
    """The one card whose words match best (more different words, then longer ones, then earlier), or None."""
    msg = plain(message)
    if re.search(INDEX["none"], msg):
        return None
    # "A website for a barber shop" is work of a web designer: the customer named after "for" does not count.
    product = {f["name"] for f in pick(message)} & (BUILT | {"presentations"})
    customer = [m.end() for m in re.finditer(r"\b(для|for)\s+(an? |the |my |our |моей |моего |нашей |нашего )?", msg)] if product else []
    found = []
    for order, p in enumerate(PROFESSIONS):
        hits = {m[0]: m.start() for m in reversed(list(re.finditer(p["words"], msg)))
                if not any(0 <= m.start() - c <= 15 for c in customer)}
        if hits and not (p["not"] and re.search(p["not"], msg)):
            found.append((-len(hits), -sum(map(len, hits)), min(hits.values()), order))
    return PROFESSIONS[min(found)[3]] if found else None


def pick(message, limit=2):
    """The detailed sets for the kind of result."""
    msg = plain(message)
    if re.search(INDEX["none"], msg):
        return []
    found = []
    for order, f in enumerate(FIELDS):
        if f["not"] and re.search(f["not"], msg):
            continue
        hits = [m.start() for m in (re.search(w, msg) for w in f["words"]) if m]
        if hits:
            found.append((-len(hits), min(hits), order, f))
    # Pictures and video have no rules here; rules apply only if a thing from the list is asked for before them.
    first = min((m.start() for m in (re.search(o, msg) for o in INDEX["other"].values()) if m), default=None)
    if first is not None and all(f[1] > first for f in found):
        return []
    chosen = [f[3] for f in sorted(found, key=lambda f: f[:3])]
    for f in list(chosen):  # an addition comes right after its base
        if f.get("with"):
            base = next(x for x in FIELDS if x["name"] == f["with"])
            chosen = [base, f] + [x for x in chosen if x not in (base, f)]
    return chosen[:limit]


def every(message):
    """Sets for the kind of result, then the card of the profession."""
    card = profession(message)
    return pick(message) + ([card] if card else [])


def by_group(line, head="## {}\n"):
    """The cards as text, group by group: line is a template with the keys of a card."""
    out, group = [], ""
    for p in PROFESSIONS:
        if p["group"] != group:
            group = p["group"]
            out.append(("\n" if out else "") + head.format(group))
        out.append(line.format(**p))
    return "\n".join(out)


def public_list():
    """docs/PROFESSIONS.md, made from professions.json."""
    return f"""# Professions and tasks

{len(PROFESSIONS)} cards. Each holds working rules, a table of checks and the sources they rest on. A card is chosen automatically by the wording of a request; when the wording does not settle it, the model that sets the level of checking chooses from this list. The {len(FIELDS)} detailed rule sets for kinds of result (websites, code, data, documents and others) are in [fields](../fields) and apply alongside a card.

Cards for health, law, finance and building give general working rules. They do not replace a licensed specialist.

""" + by_group("| [{title}](../{path}) | {ru} | {about} |".replace("{path}", "fields/{file}"), "## {}\n\n| Profession | По-русски | Covers |\n|---|---|---|") + "\n"


def check_part(text):
    return text.partition("## Checks")[2].split("\n## ")[0].strip()


if __name__ == "__main__":
    if sys.argv[1:2] == ["--page"]:
        (HERE.parent / "docs/PROFESSIONS.md").write_text(public_list(), encoding="utf-8")
        sys.exit()
    if sys.argv[1:2] == ["--list"]:
        chosen = FIELDS + PROFESSIONS
    elif sys.argv[1:]:
        chosen = every(" ".join(sys.argv[1:]))
    else:
        sys.exit(__doc__)
    for f in chosen:
        print(f"{f['name']}: {f['about']} · {HERE / f['file']}")
    sys.exit(0 if chosen else 1)
