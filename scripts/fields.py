#!/usr/bin/env python3
"""Picks the professional rules that fit a message by its words. No network, no model.

python3 fields.py "make a landing page with 3D"   names and paths: up to two sets and one profession card
python3 fields.py --list                          all sets and cards
python3 fields.py --page                          rewrites docs/PROFESSIONS.md after a card, method or skill set changed
Nothing fits: no output, exit code 1."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "fields"
if not HERE.is_dir():  # in the plugins for other programs the rules are part of a skill
    HERE = HERE.parent / "skills/professional-rules/references"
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


def methods(name):
    """The working methods of a profession: [(title, stems, steps)]."""
    path = HERE / "methods" / f"{name}.md"
    if not path.is_file():
        return []
    return [(m[1].strip(), [plain(w) for w in m[2].split(",") if w.strip()], m[3].strip()) for m in
            re.finditer(r"(?ms)^## ([^\n]+)\n<!-- words: ([^\n]+?) -->\n(.+?)(?=^## |\Z)", path.read_text(encoding="utf-8"))]


def method(name, message):
    """The one method whose stems fit the message best (heavier sum, then longer, then earlier), or None.
    A stem that already names the profession ("newsletter" for an email marketer) tells little about the task: half the weight."""
    msg, found = plain(message), []
    own = next(p["words"] for p in PROFESSIONS if p["name"] == name)
    for order, (title, stems, steps) in enumerate(methods(name)):
        hits = [w for w in stems if re.search(stem(w), msg)]
        if hits:
            found.append((-sum(1 if re.search(own, w) else 2 for w in hits), -sum(map(len, hits)), order, title, steps))
    return min(found)[3:] if found else None


def stem(word):
    """A stem matches at the start of a word. A short one would catch strangers ("ad" in "address"), so it needs the whole word."""
    if len(word) <= 4 and word.isascii():
        return rf"\b{re.escape(word)}(s|es|\w?ed|\w?ing|\w?er)?\b"
    return rf"\b{re.escape(word)}" + (r"\b" if len(word) <= 2 else "")


def ready(name, message):
    """The card and one method as text: inserted into the request, so the model spends no step on opening files.
    Sources stay in the file; other methods are only named."""
    path = HERE / "professions" / f"{name}.md"
    card = re.sub(r" ?\[\d+\]", "", path.read_text(encoding="utf-8").partition("\n## Sources")[0]).strip()
    title, _, body = card[2:].partition("\n")
    out = f"FIELD RULES, {title} ({path}):\n" + re.sub(r"\n{2,}", "\n", body.replace("## Checks", "Checks:")).strip()
    best = method(name, message)
    if best:
        out += f"\n\nMETHOD, {best[0]}:\n{best[1]}"
    rest = [t for t, _, _ in methods(name) if not best or t != best[0]]
    if rest:
        out += f"\n\n{'Other methods' if best else 'Methods'}, open only if the task needs one: {'; '.join(rest)} ({HERE / 'methods' / (name + '.md')})"
    return out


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
    packs = json.loads((HERE.parent / "tools/packs.json").read_text(encoding="utf-8"))["packs"]
    rows = by_group("| [{title}](../fields/{file}) | {ru} | {about} | @{name}@ | ={name}= |", "## {}\n\n| Profession | По-русски | Covers | Methods | Skill sets |\n|---|---|---|---|---|")
    rows = re.sub(r"@([a-z0-9-]+)@", lambda m: f"[{'; '.join(t for t, _, _ in methods(m[1]))}](../fields/methods/{m[1]}.md)", rows)
    rows = re.sub(r"=([a-z0-9-]+)=", lambda m: ", ".join(f"[{k['name']}](#{k['name']})" for k in packs if m[1] in k["professions"]) or "–", rows)
    sets = "\n".join(f"| <a id=\"{k['name']}\"></a>[{k['name']}]({k['source']}) | {k['gives']} | {k['skills']} | {k['tokens']} | {k['licence']} | `{k['install'].split(' && ')[0]}`<br>`{k['install'].split(' && ')[1]}` |" for k in packs)
    return f"""# Professions and tasks

{len(PROFESSIONS)} cards and {sum(len(methods(p["name"])) for p in PROFESSIONS)} working methods. Each holds working rules, a table of checks and the sources they rest on. A card is chosen automatically by the wording of a request; when the wording does not settle it, the model that sets the level of checking chooses from this list. The {len(FIELDS)} detailed rule sets for kinds of result (websites, code, data, documents and others) are in [fields](../fields) and apply alongside a card.

Cards for health, law, finance and building give general working rules. They do not replace a licensed specialist.

## What a request receives

The card of the profession and the one method that fits the request. The other methods are only named, with the path to their file. A request that belongs to no profession receives nothing.

""" + rows + f"""

## Skill sets by other authors

Optional. The descriptions of installed skills are loaded into every chat, so a set is worth installing for work done almost every day. The column "Tokens" is an estimate of that constant load. The sets were read and their installation was tested; the skills themselves were not used. Nothing is installed without your consent.

| Set | Covers | Skills | Tokens in every chat | Licence | Installation |
|---|---|---|---|---|---|
{sets}""" + "\n"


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
