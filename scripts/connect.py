"""taskoutfit in other AI programs: Copilot CLI, Codex, Gemini CLI, OpenCode, Cursor, and in a project folder for a team.
Skills go to the common folder ~/.agents/skills. Rules go into the program's own rules file as one marked block after the person's text.
The text outside the block is preserved; disconnecting restores the file to its earlier state."""
import hashlib, os, re, shutil, sys, time
from pathlib import Path

import fields as field_rules, home

USER = Path.home()
KNOWN = home.HOME / "programs.json"   # what is connected and which files are ours
START, END = "<!-- taskoutfit:start (kept by taskoutfit; your own text goes outside this block) -->", "<!-- taskoutfit:end -->"
BLOCK = re.compile(re.escape("<!-- taskoutfit:start") + r".*?" + re.escape(END) + r"\n?", re.S)


def place(env, default, *rest):
    return Path(os.environ.get(env) or USER / default).expanduser().joinpath(*rest)


# name, title, command, folder that shows it is here, rules file, checked by us
PROGRAMS = {
    "copilot": dict(title="GitHub Copilot CLI", command="copilot", folder=place("COPILOT_HOME", ".copilot"), rules=place("COPILOT_HOME", ".copilot", "copilot-instructions.md"), checked=True),
    "codex": dict(title="Codex", command="codex", folder=place("CODEX_HOME", ".codex"), rules=place("CODEX_HOME", ".codex", "AGENTS.md")),
    "gemini": dict(title="Gemini CLI", command="gemini", folder=USER / ".gemini", rules=USER / ".gemini/GEMINI.md"),
    "opencode": dict(title="OpenCode", command="opencode", folder=USER / ".config/opencode", rules=USER / ".config/opencode/AGENTS.md"),
    "cursor": dict(title="Cursor", command="cursor", folder=USER / ".cursor", rules=None),
}
SKILLS = USER / ".agents/skills"
PARTS = ("pipeline", "brief", "fields", "rules", "memory", "plan", "prompt", "full_check")  # the parts that work outside Claude Code

OURS = {"write-ai-prompt": "prompt", "plan-big-job": "plan", "full-check": "full_check", "professional-rules": "fields"}  # skill and its part


class Stop(Exception):
    """Something of the person's is in the way; nothing was changed."""


def found():
    return [n for n, p in PROGRAMS.items() if p["folder"].is_dir() or shutil.which(p["command"])]


def known():
    d = home.data(KNOWN)
    return {"programs": d.get("programs") or {}, "skills": d.get("skills") or {}, "app": d.get("app")}


def keep(d):
    d["app"] = str(home.ROOT)
    home.write(KNOWN, home.json.dumps(d, ensure_ascii=False, indent=1) + "\n")


def mark(body):
    return hashlib.sha256(body).hexdigest()


# Rules

def rules_text(personal=True, script="scripts/setup.py"):
    """The working rules for a program without our hooks. In a team's project nothing personal goes in.
    script: what keeps a correction there."""
    a = home.answers() if personal else {}
    on = lambda part: not personal or home.has(part, a)
    out = ["# How to work", "The person installed these rules (taskoutfit). Their own words and rules win where they differ."]
    if on("rules"):
        always = home.rule("Always").partition("\n")[2]
        out += [always, home.rule("Pace " + (a["pace"] if a.get("pace") in home.PACES else "balanced"))]
    out += [home.rule(name) for part, name in (("brief", "Elsewhere brief"), ("pipeline", "Elsewhere checks"), ("fields", "Elsewhere fields")) if on(part)]
    names = [n for n, part in OURS.items() if n != "professional-rules" and on(part)]
    if len(names) == 3:
        out.append(home.rule("Elsewhere skills"))
    elif names:
        out.append("- Skills to use when they fit: " + ", ".join(names) + ".")
    if personal:
        if a.get("language"):
            out.append(f"- Answer in this language: {a['language']}. A text for someone else is written in the language of its reader.")
        if a.get("work"):
            out.append("- The person mostly does: " + ", ".join(a["work"]) + ".")
        if home.notes(home.PROFILE, 10):
            out.append("## Preferences of the person\n" + home.notes(home.PROFILE, 2500))
        if on("memory"):
            out.append(home.rule("Elsewhere memory").replace("{script}", str(home.ROOT / script)))
            said = home.notes(home.CORRECTIONS, 3000)
            if said:
                out.append("## Corrections of the person, do not repeat these mistakes\n" + said)
            if home.topics():
                out.append(f"Corrections by topic, read the matching file before work on that topic: {home.TOPICS}/ " + ", ".join(t + ".md" for t in home.topics()))
    return "\n".join(out).replace(END, "").replace("<!-- taskoutfit:start", "")


def read(path):
    return path.read_bytes().decode("utf-8") if path.is_file() else ""


def put(path, body):
    """Replace a file at once, keep its rights and follow a link, as people with dotfiles have it."""
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}")
    tmp.write_bytes(body.encode("utf-8"))
    if path.exists():
        shutil.copymode(path, tmp)
    tmp.replace(path)


def check(path):
    try:
        body = read(path)
    except UnicodeDecodeError:
        raise Stop(f"{path} is not in UTF-8, so it was left alone")
    if body.count("<!-- taskoutfit:start") != body.count(END) or body.count(END) > 1:
        raise Stop(f"The taskoutfit block in {path} is damaged. Delete it from the line taskoutfit:start to taskoutfit:end and repeat")
    return body


def write_rules(path, text):
    """Put or refresh the block. Returns what is needed to give the file back as it was."""
    was, body, block = path.is_file(), check(path), f"{START}\n{text}\n{END}\n"
    if BLOCK.search(body):
        put(path, BLOCK.sub(lambda _: block, body, count=1))
        return None
    if body:
        copy = home.HOME / "backups/rules" / f"{time.strftime('%Y-%m-%d_%H-%M-%S')}-{path.parent.name.strip('.')}-{path.name}"
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, copy)
    gap = "" if not body else "\n" if body.endswith("\n") else "\n\n"
    put(path, body + gap + block)
    return {"gap": gap, "new": not was}


def clear_rules(path, how):
    body = check(path)
    m = BLOCK.search(body)
    if not m:
        return
    before, gap = body[:m.start()], how.get("gap", "")
    if gap and before.endswith(gap):
        before = before[:-len(gap)]
    rest = before + body[m.end():]
    if how.get("new") and not rest.strip():
        path.unlink()
    else:
        put(path, rest)


# Skills

def portable():
    """The skills that work without Claude Code: {skill name: {file: text}}. The names say what each is for, because some tools show only names."""
    out = {}
    for name, new in (("prompt", "write-ai-prompt"), ("plan", "plan-big-job"), ("full-check", "full-check")):
        src = home.ROOT / "skills" / name
        out[new] = {f.relative_to(src).as_posix(): f.read_text(encoding="utf-8") for f in sorted(src.rglob("*.md"))}
        out[new]["SKILL.md"] = out[new]["SKILL.md"].replace(f"name: {name}\n", f"name: {new}\n", 1)
    rows = "\n".join(f"| {f['about']} | [{f['file']}](references/{f['file']}) |" for f in field_rules.FIELDS)
    out["professional-rules"] = {"SKILL.md": f"""---
name: professional-rules
description: Professional requirements and checks with numbers for making a website, app, program, bot, document, presentation, table, research, data work or business text, and working rules and methods for {len(field_rules.PROFESSIONS)} professions, from accountant to veterinarian. Use before starting such work and again before handing it over.
---
# Professional rules

Open the one file that fits the task, two at most, and the card of the profession whose work it is, if there is one: [professions.md](references/professions.md) lists them, each with a file of three working methods: use the one that fits. Read its rules before you start, and go through its table of checks on the finished result. The person's own words win over these rules. Nothing fits: [new-field.md](references/new-field.md) says how to find the rules yourself.

| Task | Rules |
|---|---|
{rows}
""", "references/new-field.md": (field_rules.HERE / "new-field.md").read_text(encoding="utf-8").partition("## Keeping the set")[0]
        .replace('`python3 scripts/fields.py "<request>"` returns nothing', "no row of the table fits"),
        "references/professions.md": "# Professions\n\n" + field_rules.by_group("- [{title}]({file}): {about}; [methods](methods/{name}.md)") + "\n",
        "references/measure.mjs": (field_rules.HERE / "measure.mjs").read_text(encoding="utf-8"),
        **{f"references/{f['file']}": (field_rules.HERE / f["file"]).read_text(encoding="utf-8") for f in field_rules.FIELDS + field_rules.PROFESSIONS},
        **{f"references/methods/{p['name']}.md": (field_rules.HERE / "methods" / f"{p['name']}.md").read_text(encoding="utf-8") for p in field_rules.PROFESSIONS}}
    return out


def wanted(personal=True):
    """{skill name: {file: text}} for the parts that are on."""
    skills = {n: f for n, f in portable().items() if not personal or home.has(OURS[n])}
    if personal:
        skills["taskoutfit"] = {"SKILL.md": home.text(home.ROOT / "prompts/elsewhere-setup.md").replace("{app}", str(home.ROOT))}
    return skills


def sync(root, skills):
    """Make our skills in this folder match. A skill of the same name that is not ours, and a file the person edited, stay as they are."""
    d, notes = known(), []
    ours = d["skills"].get(str(root), {})
    new = {}
    for name, files in skills.items():
        if (root / name).exists() and not any(p.startswith(name + "/") for p in ours):
            notes.append(f"{root / name} is your own skill with the same name, ours was not added")
            continue
        for path, body in files.items():
            rel, raw = f"{name}/{path}", body.encode("utf-8")
            f = root / rel
            if f.is_file() and mark(f.read_bytes()) not in (ours.get(rel), mark(raw)):
                notes.append(f"{f} was changed by you and stays yours")
                new[rel] = ours.get(rel, "")
                continue
            if not f.is_file() or f.read_bytes() != raw:
                put(f, body)
            new[rel] = mark(raw)
    for rel in set(ours) - set(new):
        f = root / rel
        if f.is_file():
            if mark(f.read_bytes()) == ours[rel]:
                f.unlink()
            else:
                notes.append(f"{f} was changed by you and stays")
        tidy(f.parent, root)
    d["skills"][str(root)] = new
    if not new:
        del d["skills"][str(root)]
        tidy(root, root.parent.parent)
    keep(d)
    return notes


def tidy(folder, top):
    """Remove folders that became empty, up to but without `top`."""
    while folder != top and top in folder.parents and folder.is_dir() and not any(folder.iterdir()):
        folder.rmdir()
        folder = folder.parent


# On and off

def rules_file(name):
    path = PROGRAMS[name]["rules"]
    own = path and path.with_name("AGENTS.override.md")
    return own if name == "codex" and own.is_file() and own.read_bytes().strip() else path  # Codex reads only this one when it is there


def connect(names):
    notes = []
    for name in names:
        if name not in PROGRAMS:
            raise Stop(f"Unknown program: {name}. Known: claude, {', '.join(PROGRAMS)}")
        if rules_file(name):
            check(rules_file(name))  # all of them before the first change
    for name in names:
        d = known()
        row = d["programs"].get(name) or {}
        path = rules_file(name)
        if name == "opencode" and not path.exists() and (home.CONFIG / "CLAUDE.md").is_file():
            path = None  # a new AGENTS.md would make OpenCode stop reading CLAUDE.md
            notes.append("OpenCode reads your ~/.claude/CLAUDE.md as long as it has no AGENTS.md of its own, so only the skills were added")
        if name == "cursor":
            notes.append("Cursor keeps general rules only in its settings. Paste them there yourself: `setup.py rules` prints them (Settings → Rules)")
        if path:
            row = {**row, "rules": str(path), **(write_rules(path, rules_text()) or {})}
        d["programs"][name] = {**row, "since": row.get("since") or time.strftime("%Y-%m-%d")}
        keep(d)
    return notes + refresh()


def disconnect(names):
    d, notes = known(), []
    for name in names:
        row = d["programs"].get(name)
        if row is None:
            notes.append(f"{name} was not connected")
            continue
        if row.get("rules"):
            clear_rules(Path(row["rules"]), row)
        del d["programs"][name]
        keep(d)
        if name.startswith("project:"):
            notes += sync(Path(name[8:]) / ".agents/skills", {})
            d = known()
    keep(d)
    if not [n for n in d["programs"] if not n.startswith("project:")]:
        notes += sync(SKILLS, {})
    return notes


def stale():
    """An update moved the plugin: the paths in the other programs' rules point to the old place."""
    d = known()
    return bool(d["programs"]) and d["app"] != str(home.ROOT)


def refresh():
    """After a changed answer, a new correction or an update: the same everywhere."""
    d, notes = known(), []
    mine = [n for n in d["programs"] if not n.startswith("project:")]
    for name in mine:
        path = d["programs"][name].get("rules")
        try:
            if path and BLOCK.search(check(Path(path))):
                write_rules(Path(path), rules_text())
            elif path:
                notes.append(f"The block in {path} was deleted by hand; connect {name} again if you want it back")
        except (Stop, OSError) as e:
            notes.append(str(e))
    if mine:
        keep(d)
        notes += sync(SKILLS, wanted())
    return notes


def project(folder):
    """For a team: the same rules and skills inside a repository, without anything personal."""
    folder = Path(folder).expanduser().resolve()
    if not folder.is_dir():
        raise Stop(f"No such folder: {folder}")
    key, path, notes, d = f"project:{folder}", folder / "AGENTS.md", [], known()
    row = d["programs"].get(key) or {"since": time.strftime("%Y-%m-%d")}
    if not path.exists() and (folder / "CLAUDE.md").is_file():
        notes.append("The project has CLAUDE.md and no AGENTS.md. Some programs stop reading CLAUDE.md when AGENTS.md appears, so only the skills were added")
    else:
        row.update(rules=str(path), **(write_rules(path, rules_text(personal=False)) or {}))
    d["programs"][key] = row
    keep(d)
    return notes + sync(folder / ".agents/skills", wanted(personal=False))


def report():
    on = known()["programs"]
    lines = [f"{'✓' if n in on else '–'} {p['title']}: {'connected' if n in on else 'found, not connected' if n in found() else 'not on this computer'}"
             for n, p in PROGRAMS.items() if n in on or n in found()]
    return "\n".join(lines + [f"✓ project {n[8:]}" for n in on if n.startswith("project:")]) or "No other AI programs were found"
