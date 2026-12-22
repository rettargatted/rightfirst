#!/usr/bin/env python3
"""Picks the professional rules that fit a message by its words. No network, no model.

python3 fields.py "make a landing page with 3D"   names and paths, up to two sets
python3 fields.py --list                          all fields
Nothing fits: no output, exit code 1."""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "fields"
INDEX = json.loads((HERE / "fields.json").read_text(encoding="utf-8"))
FIELDS = INDEX["fields"]


def pick(message, limit=2):
    msg = message[:4000].strip().lower().replace("ё", "е")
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


def check_part(text):
    return text.partition("## Checks")[2].split("\n## ")[0].strip()


if __name__ == "__main__":
    if sys.argv[1:2] == ["--list"]:
        chosen = FIELDS
    elif sys.argv[1:]:
        chosen = pick(" ".join(sys.argv[1:]))
    else:
        sys.exit(__doc__)
    for f in chosen:
        print(f"{f['name']}: {f['about']} · {HERE / f['file']}")
    sys.exit(0 if chosen else 1)
