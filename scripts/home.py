"""What taskoutfit knows about this person: setup answers, own rules, corrections, list of skills, backups.
All of it is in one folder, <Claude config>/taskoutfit. This module only reads the person's CLAUDE.md, settings and skills; approved changes to them are made by improve.py."""
import json, os, re, subprocess, sys, tarfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser()
ALONE = Path.home() / ".taskoutfit/data"  # for people without Claude Code
HOME = CONFIG / "taskoutfit"
if not os.environ.get("CLAUDE_CONFIG_DIR") and not (HOME / "setup.json").exists() and ((ALONE / "setup.json").exists() or not CONFIG.is_dir()):
    HOME = ALONE
SETUP, PROFILE, CORRECTIONS, TOPICS = HOME / "setup.json", HOME / "profile.md", HOME / "corrections.md", HOME / "corrections"
CATALOG, BACKUPS = HOME / "skills.json", HOME / "backups"
KEEP, WEEK, BIG = 8, 7 * 86400, 1_000_000
PARTS = {
    "pipeline": "determines the depth of checking for each request and returns work whose checks are outstanding",
    "model": "has a less expensive model answer the requests that do not need the model of the chat",
    "brief": "develops a short request for something new into a full brief",
    "fields": "rules of the relevant profession: 13 detailed standards and 142 professions and tasks with working methods",
    "rules": "general working rules at the start of each chat",
    "memory": "stores your corrections and applies them in later work",
    "skills": "takes your installed skills into account and selects the suitable one",
    "guard": "asks before a command that would destroy work: deleted folders, lost changes, rewritten history, dropped tables",
    "output": "shortens long output of tests, builds and installers before the model reads it; the full text is kept",
    "resume": "notes where a chat stopped, so that the next one in the same folder can go on",
    "tools": "recommends a reviewed skill or connector when a task requires one; installation requires your approval",
    "plan": "manages large projects across several chats",
    "prompt": "prepares prompts for other AI tools",
    "full_check": "extended review for health, money, law and irreversible deletion",
    "backup": "weekly local copy of your Claude settings",
}
NAMES = {  # what a person may call a part: "taskoutfit off checks", «выключи в taskoutfit память»
    "pipeline": ("checks", "levels", "проверки", "проверку", "уровни", "проверка"),
    "model": ("models", "model choice", "модель", "выбор модели", "модели"),
    "brief": ("briefs", "описание", "описания", "описание задачи", "брифы", "бриф"),
    "fields": ("professional rules", "field rules", "правила профессий", "профессиональные правила"),
    "rules": ("working rules", "правила работы", "правила", "общие правила"),
    "memory": ("corrections", "память", "исправления", "memory"),
    "skills": ("my skills", "мои навыки"),
    "guard": ("guard", "command guard", "защита", "защиту", "защита команд", "защиту команд"),
    "output": ("short output", "shortening", "сокращение", "сокращение вывода"),
    "resume": ("continuation", "notes", "продолжение", "заметки"),
    "tools": ("tool offers", "offers", "советы", "советы инструментов", "предложения", "подбор инструментов"),
    "plan": ("planner", "plans", "план", "планы", "планировщик"),
    "prompt": ("prompt writer", "prompts", "промпт", "промпты", "написание промптов"),
    "full_check": ("strict check", "full check", "строгая проверка", "строгую проверку", "полную проверку"),
    "backup": ("backups", "copies", "копии", "копию"),
}
PACES = {  # what the answer about cost changes in the plugin's options
    "economical": {"max_level": 2, "full_per_day": 0},
    "balanced": {},
    "careful": {"full_per_day": 6},
}


def text(path, limit=20_000):
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            return f.read(limit)
    except OSError:
        return ""


def data(path):
    try:
        d = json.loads(text(path, 5_000_000))
        return d if isinstance(d, dict) else {}
    except ValueError:
        return {}


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}")
    tmp.write_text(content, encoding="utf-8")
    tmp.replace(path)


def answers():
    return data(SETUP)


def save(d):
    write(SETUP, json.dumps(d, ensure_ascii=False, indent=1) + "\n")


def closed():
    """Parts an organization switched off for everyone, from the plugin's option parts_off."""
    return {part_named(x) for x in (os.environ.get("CLAUDE_PLUGIN_OPTION_PARTS_OFF") or "").split(",")} - {None}


def part_named(words):
    words = re.sub(r"\s+", " ", words).strip().lower()
    return next((p for p, names in NAMES.items() if words in (p, p.replace("_", " "), *names)), None)


def switch(part, on):
    a = answers()
    a["parts"] = {**(a["parts"] if isinstance(a.get("parts"), dict) else {}), part: on}
    save(a)


def has(part, a=None):
    if part in closed():
        return False
    parts = (answers() if a is None else a).get("parts")
    return (parts if isinstance(parts, dict) else {}).get(part, True) is not False


def chosen(key):
    """A plugin option that follows from the setup answers, or None."""
    a = answers()
    if key == "brief" and not has("brief", a) or key == "field_rules" and not has("fields", a):
        return False
    if key == "projects_dir":
        return a.get("projects") or None
    return PACES.get(a.get("pace"), {}).get(key)


# Rules and corrections

def notes(path, limit):
    """The person's own lines, without headings and hints."""
    lines = [x for x in re.sub(r"<!--.*?-->", "", text(path), flags=re.S).splitlines() if x.strip() and not x.startswith("#")]
    return "\n".join(lines)[-limit:]


def topics():
    return sorted(p.stem for p in TOPICS.glob("*.md")) if TOPICS.is_dir() else []


def own_files():
    """Files with the person's preferences that a separate agent has to read."""
    return ([PROFILE] if notes(PROFILE, 10) else []) + ([CORRECTIONS] if has("memory") and notes(CORRECTIONS, 10) else [])


def work_rules():
    """How to work: with an ordinary small job the chat does without them, a level that starts brings them."""
    a = answers()
    if not has("rules", a):
        return ""
    return "\n\n".join([rule("Always")] + ([rule("Pace " + a["pace"])] if a.get("pace") in PACES and a["pace"] != "balanced" else []) + [rule("Browser")])


def session_rules(later=False):
    """The text a chat gets at its start. The parts that are switched off are left out.
    later: the rules of work come with the job that needs them, not at the start."""
    a, out = answers(), []
    if has("rules", a):
        out.append(rule("Lean"))
    if has("rules", a) and not later:
        out.append(work_rules())
    elif has("rules", a) and a.get("pace") == "economical":
        out.append(rule("Pace economical"))
    if a.get("language"):
        out.append(f"Answer in this language: {a['language']}. A text for someone else is written in the language of its reader.")
    if a.get("work"):
        out.append("The person mostly does: " + ", ".join(a["work"]) + ".")
    skipped = [s for part, s in (("full_check", "full-check"), ("plan", "plan"), ("prompt", "prompt")) if not has(part, a)]
    if skipped:
        out.append("The person switched these skills off, do not use them unless asked by name: " + ", ".join("taskoutfit:" + s for s in skipped) + ".")
    if has("tools", a):
        out.append(rule("Tools").replace("{tools}", str(ROOT / "scripts/tools.py")))
    own = notes(PROFILE, 2500)
    if own:
        out.append("THE PERSON'S PREFERENCES:\n" + own)
    if has("memory", a):
        out.append(rule("Memory").replace("{script}", str(ROOT / "scripts/setup.py")))
        said = notes(CORRECTIONS, 3000)
        if said:
            out.append("CORRECTIONS OF THE PERSON (do not repeat these mistakes):\n" + said)
        if topics():
            out.append(f"Corrections by topic, read the matching file before work on that topic: {TOPICS}/ " + ", ".join(t + ".md" for t in topics()))
    return "\n\n".join(out)[:9500]


def rule(name):
    m = re.search(rf"^# {re.escape(name)}\n(.*?)(?=^# |\Z)", text(ROOT / "prompts/rules.md"), re.S | re.M)
    return m[1].strip()


def remember(line, topic=""):
    """Keep a correction. Returns the file, or None if the same line is already there."""
    line = re.sub(r"\s+", " ", line).strip()[:500]
    topic = re.sub(r"[^\w-]+", "-", topic.strip().lower()).strip("-")[:40]
    path = TOPICS / f"{topic}.md" if topic else CORRECTIONS
    old = text(path, 1_000_000)
    if not line or any(x.partition(" · ")[2].lower() == line.lower() for x in old.splitlines()):
        return None
    write(path, (old or f"# Corrections{': ' + topic if topic else ''}\n\n").rstrip("\n") + f"\n- {time.strftime('%Y-%m-%d')} · {line}\n")
    return path


# The person's own skills

def head(path):
    """name and description from the top of a SKILL.md, without a YAML library."""
    m = re.match(r"---\s*\n(.*?)\n---", text(path, 6000), re.S)
    found = {}
    for key in ("name", "description"):
        x = re.search(rf"^{key}:[ \t]*(?:[>|][+-]?[ \t]*\n)?(.*(?:\n[ \t]+.*)*)", m[1] if m else "", re.M)
        found[key] = re.sub(r"\s+", " ", x[1]).strip(" \"'") if x else ""
    return found["name"] or path.parent.name, found["description"]


def find_skills():
    """Skills in the person's own folder and in their enabled plugins, except this one."""
    found = {}
    for p in sorted((CONFIG / "skills").glob("*/SKILL.md")):
        name, about = head(p)
        found[name] = {"about": about[:160], "path": str(p)}
    on = data(CONFIG / "settings.json").get("enabledPlugins")
    installed = data(CONFIG / "plugins/installed_plugins.json").get("plugins")
    for key, places in (installed if isinstance(installed, dict) else {}).items():
        plugin = key.split("@")[0]
        if plugin == "taskoutfit" or not isinstance(on, dict) or not on.get(key) or not isinstance(places, list):
            continue
        for place in places[-1:]:
            where = place.get("installPath") if isinstance(place, dict) else None
            for p in sorted(Path(where).glob("skills/*/SKILL.md")) if where else []:
                name, about = head(p)
                found[f"{plugin}:{name}"] = {"about": about[:160], "path": str(p)}
    return found


def list_skills():
    found = find_skills()
    write(CATALOG, json.dumps(found, ensure_ascii=False, indent=1) + "\n")
    return found


def skills_text(limit=3000):
    """For the brief: one short line per skill."""
    if not has("skills"):
        return ""
    lines = [f"{n}: {x['about'][:90]}" for n, x in data(CATALOG).items()]
    return "\n".join(lines)[:limit]


def skill_path(brief):
    """The brief names a skill with a line `SKILL: name`; the code finds its file."""
    m = re.search(r"^\W*SKILL\W+([\w:.-]+)", brief, re.M)
    x = data(CATALOG).get(m[1].strip(".:")) if m and has("skills") else None
    return x["path"] if x and Path(x["path"]).is_file() else ""


# Backups

def backups():
    return sorted(BACKUPS.glob("*.tar.gz")) if BACKUPS.is_dir() else []


def backup():
    """A copy of the person's Claude setup. Big files, links and folders of programs are left out."""
    BACKUPS.mkdir(parents=True, exist_ok=True)
    path = BACKUPS / time.strftime("%Y-%m-%d_%H-%M-%S.tar.gz")
    tmp = path.with_suffix(".part")
    skip = {".git", "node_modules", "__pycache__", "venv", ".venv", "backups"}

    def keep(info):
        if set(Path(info.name).parts) & skip or not (info.isdir() or info.isfile()) or info.size > BIG:
            return None
        return info

    with os.fdopen(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as f, tarfile.open(fileobj=f, mode="w:gz") as tar:
        for name in ("CLAUDE.md", "settings.json", "keybindings.json", "skills", "agents", "commands", "rules", "output-styles", "hooks", "taskoutfit"):
            if (CONFIG / name).exists():
                tar.add(CONFIG / name, arcname=name, filter=keep)
    tmp.replace(path)
    for old in backups()[:-KEEP]:
        old.unlink()
    return path


def upkeep():
    """Once in a while, in the background: a fresh list of skills, a weekly copy, the other programs after an update."""
    import connect
    if connect.stale():
        connect.refresh()
    if has("skills"):
        list_skills()
    last = backups()
    if has("backup") and CONFIG.is_dir() and (not last or time.time() - last[-1].stat().st_mtime > WEEK):
        backup()


def start_upkeep():
    last = backups()
    fresh = lambda p, age: p.exists() and time.time() - p.stat().st_mtime < age
    import connect
    if not connect.stale() and (not has("skills") or fresh(CATALOG, 86400)) and (not has("backup") or last and fresh(last[-1], WEEK)):
        return
    subprocess.Popen([sys.executable, str(ROOT / "scripts/setup.py"), "upkeep"], stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def report(without=()):
    """What is on, for `taskoutfit status` and the end of the setup."""
    a = answers()
    last = backups()
    extra = {"skills": f"{len(data(CATALOG))} found", "backup": f"last {last[-1].name[:10]}" if last else "none yet",
             "memory": f"{len([x for x in text(CORRECTIONS).splitlines() if x.startswith('- ')])} general, topics: {', '.join(topics()) or 'none'}"}
    lines = [f"Setup: {'done' if a.get('done') else 'not done yet, working with defaults'}; language: {a.get('language') or 'as you write'}; "
             f"pace: {a.get('pace') or 'balanced'}"]
    lines += [f"{'✓' if has(p, a) else '–'} {NAMES[p][0]}: {about}" + (f" ({extra[p]})" if p in extra and has(p, a) else "") + (" [switched off by your organization]" if p in closed() else "") for p, about in PARTS.items() if p not in without]
    return "\n".join(lines + [f"Your files: {HOME}"])
