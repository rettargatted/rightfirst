#!/usr/bin/env python3
"""Additions and corrections to the person's own CLAUDE.md, rules, skills and agents. No model calls and no network.
Every change is shown first, is applied only with the code printed under it, and can be undone.

improve.py look                          what could work better in the current setup; changes nothing
improve.py add [--topics a,b]            show the missing working rules as one marked block for CLAUDE.md
               [--text <draft>]          the same with a text prepared by the assistant, for example in the person's language
improve.py change <file> --to <draft>    show the difference between a file and a prepared draft of it
    … --yes <code>                       apply exactly what was shown; a copy of the file is kept
improve.py undo [--yes]                  show, and with --yes return, the files as they were"""
import argparse, difflib, hashlib, json, os, re, sys, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import connect, home

DONE = home.HOME / "changes.json"          # what was changed, the latest last
COPIES = home.HOME / "changed-files"       # the files as they were
RULES = home.CONFIG / "CLAUDE.md"
LONG = 200                                 # lines; the official advice for one CLAUDE.md
FOLDERS = {"rules", "skills", "agents", "commands", "output-styles"}
SHUT = ("permissions", "sandbox", "hooks", "env", "apiKeyHelper", "enabledPlugins", "extraKnownMarketplaces")
TOPICS = {  # a topic is covered if the person's file already speaks about it
    "result": r"\bverif|\btest(s|ed|ing)?\b|check (the|your|that)|провер|сверя|сверь|тест",
    "facts": r"\bsources?\b|made[- ]up|invent|hallucinat|not sure|uncertain|источник|выдум|не уверен|первоисточ",
    "scope": r"\bscope\b|only what|unrelated|minimal (change|diff)|лишн|только то|не трога|ничего сверх",
    "files": r"overwrit|\bdelet|irreversib|backup|удал|перезапис|необратим|резервн",
    "answer": r"concise|brief|\bshort\b|tone|format of|bullet|кратк|коротк|\bтон\b|стиль ответ|как отвечать",
    "stuck": r"second (time|attempt)|twice|root cause|\bstuck\b|дважды|второй раз|найти причин|корнев",
}


def sha(body):
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def log():
    d = home.data(DONE).get("changes")
    return d if isinstance(d, list) else []


def keep(changes):
    home.write(DONE, json.dumps({"changes": changes}, ensure_ascii=False, indent=1) + "\n")


def missing(body):
    return [t for t, rx in TOPICS.items() if not re.search(rx, body, re.I)]


def supplement(topics):
    return "## Working rules\n" + "\n".join("- " + home.rule("Supplement " + t) for t in topics)


# Look

def look():
    out = []
    body = connect.read(RULES)
    own = connect.BLOCK.sub("", body)
    files = [RULES] + sorted((home.CONFIG / "rules").rglob("*.md"))
    if not own.strip():
        out.append("CLAUDE.md: none yet. It can be started with the basic working rules: improve.py add")
    else:
        lines = own.splitlines()
        out.append(f"CLAUDE.md: {len(lines)} lines, about {len(own) // 4} tokens in every chat")
        if len(lines) > LONG:
            out.append(f"- Longer than {LONG} lines. Procedures of many steps belong in a skill, rules for one kind of file in rules/ with `paths`.")
        gone = missing(own)
        if gone and not connect.BLOCK.search(body):
            out.append(f"- Nothing found about: {', '.join(gone)}. Read the file: if that is so, improve.py add --topics {','.join(gone)}")
    seen = {}
    for f in files:
        text = connect.BLOCK.sub("", home.text(f, 1_000_000))
        for n, line in enumerate(re.sub(r"```.*?```", lambda m: "\n" * m[0].count("\n"), text, flags=re.S).splitlines(), 1):
            key = re.sub(r"\W+", " ", line).strip().lower()
            if len(key) > 30:
                if key in seen:
                    out.append(f"- The same rule twice: {f.name}:{n} and {seen[key]}")
                seen.setdefault(key, f"{f.name}:{n}")
            for link in re.findall(r"(?:^|\s)@((?:~|\.{0,2})/?[\w./~-]+\.md)\b", line):
                if not (f.parent / Path(link).expanduser()).exists():
                    out.append(f"- {f.name}:{n} imports a file that does not exist: {link}")
    for f in sorted((home.CONFIG / "skills").glob("*/SKILL.md")):
        name, about = home.head(f)
        size = home.text(f, 1_000_000).count("\n")
        if len(about) < 40:
            out.append(f"- Skill {name}: the description is {'missing' if not about else 'very short'}, so it is hard to choose by itself. {f}")
        elif not re.search(r"\b(use|when|whenever|trigger|only)|когда|использ|если|запуск", about, re.I):
            out.append(f"- Skill {name}: the description does not say when to use it. {f}")
        if size > 500:
            out.append(f"- Skill {name}: {size} lines; details can move to files next to it. {f}")
    settings = home.CONFIG / "settings.json"
    if settings.is_file():
        try:
            json.loads(settings.read_text(encoding="utf-8"))
        except ValueError as e:
            out.append(f"- settings.json is not valid JSON ({e}), Claude Code may ignore it")
    print("\n".join(out))
    print("\nThese are signs, not a verdict: read the file before suggesting a change. Nothing was changed.")


# Change

def allowed(path):
    """Only instructions for the assistant, and settings.json without its security part."""
    path = Path(os.path.normpath(path.expanduser().absolute()))
    full, base = path.resolve(), home.CONFIG.resolve()
    if base / "plugins" in full.parents:
        raise connect.Stop(f"{path} belongs to a plugin and would be overwritten by its update")
    rel = next((x.relative_to(b) for x, b in ((path, home.CONFIG.absolute()), (full, base)) if b in x.parents), None)
    if rel and (str(rel) in ("CLAUDE.md", "settings.json") or rel.parts[0] in FOLDERS and path.suffix == ".md"):
        return path
    if path.name in ("CLAUDE.md", "AGENTS.md", "GEMINI.md", "CLAUDE.local.md") or path.suffix == ".md" and path.parent.name == "rules" and path.parent.parent.name == ".claude":
        return path
    raise connect.Stop(f"{path} is not a file with instructions for the assistant")


def rights(body):
    """Lines of a skill or an agent that give it access to tools."""
    m = re.match(r"---\s*\n(.*?)\n---", body, re.S)
    return re.findall(r"^(?:allowed-tools|tools|permissionMode|hooks|mcpServers|disallowed-?[tT]ools|disable-model-invocation):.*(?:\n[ \t-]+.*)*", m[1] if m else "", re.M)


def safe(path, was, new):
    if path.name == "settings.json":
        try:
            a, b = json.loads(was or "{}"), json.loads(new)
        except ValueError as e:
            raise connect.Stop(f"settings.json would not be valid JSON: {e}")
        touched = [k for k in SHUT if a.get(k) != b.get(k)]
        if touched:
            raise connect.Stop(f"Access and security settings are changed only by the person: {', '.join(touched)}")
    elif rights(was) != rights(new):
        raise connect.Stop(f"The tool access of {path.parent.name}/{path.name} is changed only by the person")


def offer(path, new, yes, how=None):
    was = connect.check(path)
    safe(path, was, new)
    if was == new:
        print("Nothing to change")
        return
    code = sha(f"{path}\0{was}\0{new}")[:8]
    if yes != code:
        print("".join(x if x.endswith("\n") else x + "\n" for x in difflib.unified_diff(was.splitlines(True), new.splitlines(True), f"{path} (now)", f"{path} (proposed)", n=2)))
        if yes:
            raise connect.Stop("The file or the text is no longer the one that was shown. Show the difference above and ask again")
        print(f"Nothing was changed yet. Show this to the person; after a yes repeat the command with --yes {code}")
        return
    changes, copy = log(), ""
    if path.is_file():
        COPIES.mkdir(parents=True, exist_ok=True, mode=0o700)
        copy = COPIES / f"{time.strftime('%Y-%m-%d_%H-%M-%S')}-{len(changes)}-{path.parent.name.strip('.')}-{path.name}"
        copy.write_bytes(path.read_bytes())
        copy.chmod(0o600)
    keep(changes + [dict(path=str(path), copy=str(copy), after=sha(new), when=time.strftime("%Y-%m-%d %H:%M"), **(how or {}))])
    connect.put(path, new)
    print(f"Changed: {path}\nThe earlier version is kept. To return it: improve.py undo --yes")


def add(topics, draft, yes):
    body = connect.check(RULES)
    unknown = [t for t in topics if t not in TOPICS]
    if unknown:
        raise connect.Stop(f"Unknown topic: {', '.join(unknown)}. Topics: {', '.join(TOPICS)}")
    text = Path(draft).expanduser().read_text(encoding="utf-8").strip() if draft else supplement(topics or missing(connect.BLOCK.sub("", body)) or [])
    if not draft and "\n" not in text.strip():
        print("CLAUDE.md already covers every basic topic, nothing to add")
        return
    if "taskoutfit:" in text:
        raise connect.Stop("The draft holds the marks of the block; leave them out")
    block = f"{connect.START}\n{text}\n{connect.END}\n"
    if connect.BLOCK.search(body):
        offer(RULES, connect.BLOCK.sub(lambda _: block, body, count=1), yes, {"block": True})
        return
    gap = "" if not body else "\n" if body.endswith("\n") else "\n\n"
    offer(RULES, body + gap + block, yes, {"block": True, "gap": gap, "new": not RULES.is_file()})


# Undo

def undo(yes=False):
    """From the latest change back. A file the person has edited since is not overwritten. Returns what is left."""
    left, stuck, notes = log(), [], []
    for c in reversed(list(left)):
        path = Path(c["path"])
        if not yes:
            notes.append(f"{c['when']}  {path}")
            continue
        now = connect.read(path) if path.is_file() else None
        copy = Path(c["copy"]) if c["copy"] else None
        if str(path) in stuck:
            continue
        if now is None and not copy:
            pass
        elif now is not None and sha(now) == c["after"]:
            if copy:
                connect.put(path, copy.read_bytes().decode("utf-8"))
            else:
                path.unlink()
        elif now is not None and c.get("block") and "gap" in c:
            try:
                connect.clear_rules(path, c)
            except connect.Stop as e:
                stuck.append(str(path))
                notes.append(f"! {e}")
                continue
        elif now is not None and c.get("block"):
            pass  # a refreshed block: the first entry takes it out
        else:
            stuck.append(str(path))
            notes.append(f"! {path} was edited or removed after the change, so it was left as it is. The earlier version: {copy or 'there was none'}")
            continue
        notes.append(f"Returned: {path}")
        left.remove(c)
        if copy and copy.is_file():
            copy.unlink()
    if yes:
        keep(left) if left else DONE.unlink(missing_ok=True)
    return left, notes


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["look", "add", "change", "undo"])
    p.add_argument("file", nargs="?", default="")
    for name in ("topics", "text", "to"):
        p.add_argument("--" + name, default="")
    p.add_argument("--yes", nargs="?", const="now", default="")
    o = p.parse_args()
    try:
        if o.what == "look":
            look()
        elif o.what == "add":
            add([t.strip() for t in o.topics.split(",") if t.strip()], o.text, o.yes)
        elif o.what == "change":
            if not o.file or not o.to:
                p.error("change needs a file and --to <draft>")
            offer(allowed(Path(o.file)), Path(o.to).expanduser().read_text(encoding="utf-8"), o.yes)
        else:
            _, notes = undo(bool(o.yes))
            print("\n".join(notes) or "No changes to undo")
            if notes and not o.yes:
                print("These files go back to their earlier versions with: improve.py undo --yes")
    except (connect.Stop, OSError, UnicodeDecodeError) as e:
        sys.exit(f"{e}. Nothing was changed.")


if __name__ == "__main__":
    main()
