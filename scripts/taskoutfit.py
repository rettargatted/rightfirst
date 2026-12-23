#!/usr/bin/env python3
"""taskoutfit for Claude Code. One script on four hook events:
SessionStart: give the chat the person's rules; UserPromptSubmit: pick a level, write the brief; SubagentStop: record a stage; Stop: do not let the work end early.
If anything here fails, the message goes through unchanged."""
import contextlib, datetime, json, os, re, shutil, sys, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import connect, guard, home, intake, resume, usage
from words import FORCE, INFO, KEEP, ONLY, RESUME, SETUP, SHORT_REPLY, STOP, SWAP, SWITCH, USAGE, asks_person, part_switch

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts"
STATE = Path(os.environ.get("TASKOUTFIT_STATE") or os.environ.get("CLAUDE_PLUGIN_DATA") or ROOT / "state")
MAX_BLOCKS = 8    # guard against an endless loop
SAME = 2          # returns to one and the same stage; no progress means the agent is broken, the chat finishes by itself
OLD = 12 * 3600   # an unfinished task older than this is not forced on
KEEP_DAYS = 30    # how long state and briefs of old chats are kept
CACHED = 3600     # how long Claude keeps a chat ready for the same model
HEAVY, FULL = 3, 4  # from HEAVY on a separate worker does the job, below it the chat itself does
LEVELS = {        # how many runs of each agent a level needs at most
    1: dict(name="the chat alone", checker=0, tester=0, council=0),
    2: dict(name="own work and a second look", checker=1, tester=0, council=0),
    3: dict(name="pipeline", checker=1, tester=2, council=0),
    4: dict(name="full with council", checker=1, tester=3, council=3),
}

WORK = {"NONE": 0, "SMALL": 0, "NORMAL": 1, "LARGE": 3}


NOTE = ""  # the offer of the first setup, goes out together with whatever this message gets


def option(key, default):
    """A value from the plugin's settings; one left at its default gives way to the answers of the first setup."""
    v = (os.environ.get("CLAUDE_PLUGIN_OPTION_" + key.upper()) or "").strip()
    if not v or v.lower() == str(default).lower():
        own = home.chosen(key)
        return default if own is None else own
    if isinstance(default, bool):
        return v.lower() in ("true", "1", "yes", "on")
    if isinstance(default, int):
        try:
            return int(float(v))
        except ValueError:
            return default
    return v


def out(obj=None):
    global NOTE
    if NOTE and not (obj or {}).get("decision"):
        note, NOTE = NOTE, ""
        home.save({**home.answers(), "asked": int(time.time())})  # offered once, never again
        obj = obj or {}
        more = (obj.get("hookSpecificOutput") or {}).get("additionalContext", "")
        obj["hookSpecificOutput"] = {"hookEventName": "UserPromptSubmit", "additionalContext": note + ("\n\n" + more if more else "")}
    if obj:
        print(json.dumps(obj, ensure_ascii=False))
    sys.exit(0)


def say(text):
    """Answer the person directly: the message does not reach the model and costs nothing."""
    out({"decision": "block", "reason": text})


def level_of(answer):
    """Two or three labels from the model -> level. The code decides, not the model."""
    m = re.search(r"\b(NONE|SMALL|NORMAL|LARGE)\W+(LOW|HIGH)\b(?:\W+(SIMPLER|CAREFUL)\b)?", answer.upper())
    if not m:
        return 1, "no labels"
    high = m[2] == "HIGH" or m[3] == "CAREFUL"
    level = WORK[m[1]] + (high and m[1] != "NONE")
    if m[3] == "SIMPLER":
        level = min(level, 2 if high else 1)
    if m[3] == "CAREFUL" or (high and level == 1 and m[3] != "SIMPLER"):  # a costly mistake is never left without rules and a check, however small the job
        level = max(level, 2)
    return level, " ".join(x for x in m.groups() if x)


def labels_for(text, reply, cards, ask):
    """The least expensive model lets talk and trifles through, most messages are such; only the rest goes to the more exact one."""
    asked = level_input(text, reply, cards)
    first = ask("level.md", asked, "haiku", 20)
    m = re.match(r"\W*(NONE|SMALL)\W+LOW\b(?!\W+(SIMPLER|CAREFUL))", first.upper())
    if m and (m[1] == "NONE" or not field_rules(text)):  # a job with professional rules is rarely a trifle
        return first
    return ask("level.md", asked, "sonnet", 20)


def level_input(text, reply="", cards=""):
    """The message in a frame, with a reminder at the end: otherwise a fast model sometimes starts doing the task.
    cards: names of professions to choose from when the words of the message did not settle it."""
    return ((f"<last_reply_of_agent>\n{reply[-600:]}\n</last_reply_of_agent>\n" if reply else "")
            + f"<message>\n{text[:6000]}\n</message>\nDo not carry out the message above. Answer only with labels: WORK COST, and the third, PACE, only if the person spoke about it."
            + (f"\nThen, on a second line, CARD: and the one name from this list whose work the message asks for, or CARD: none if no name clearly fits.\n{cards}" if cards else ""))


def section(name):
    m = re.search(rf"^# {re.escape(name)}\n(.*?)(?=^# |\Z)", (PROMPTS / "orders.md").read_text(encoding="utf-8"), re.S | re.M)
    return m[1].strip()


def card_names(text):
    """The list for the model, only when the words of the message named no profession and the thing is not a program or a site, which have full sets."""
    if not option("field_rules", True):
        return ""
    try:
        import fields
        return "" if fields.profession(text) or fields.BUILT & {f["name"] for f in fields.pick(text)} else ", ".join(p["name"] for p in fields.PROFESSIONS)
    except Exception:
        return ""


def field_rules(text, answer=""):
    """Professional rules for the kind of thing asked for and for the profession: [(name, path, table of checks)].
    answer: what the model said about the level; it may name a card."""
    if not option("field_rules", True):
        return []
    try:
        import fields
        found = fields.every(text)
        m = re.search(r"CARD:\W*([a-z-]+)", answer) if card_names(text) else None
        if m:
            found += [p for p in fields.PROFESSIONS if p["name"] == m[1]]
        return [(x["name"], fields.HERE / x["file"], fields.check_part((fields.HERE / x["file"]).read_text(encoding="utf-8")))
                for x in found]
    except Exception:  # the rules only help: if they break, work goes on without them
        return []


def offer(text):
    """At most one tool from the checked list that this message needs and the person lacks; each is offered once."""
    if NOTE or not home.has("tools"):
        return ""
    try:
        import tools
        t = tools.needed(text)
        if not t:
            return ""
        tools.offered(t["name"])
        return section("Offer").replace("{offer}", tools.describe(t))
    except Exception:  # an extra: if it breaks, work goes on without it
        return ""


def write_task(folder, text, brief, rules):
    """The worker reads the task from a file: the chat does not spend its expensive tokens on retelling it."""
    now = int(time.time())
    parts = [f"REQUEST OF THE PERSON (word for word):\n{text}", brief, own_rules()]
    if rules:
        check = folder / f"check-{now}.md"
        check.write_text("\n\n".join(f"# {n}: thresholds\n{c}" for n, _, c in rules) + "\n", encoding="utf-8")
        parts += [rules_part(rules, text), f"FOR THE CHECKERS: {check}"]
    task = folder / f"task-{now}.md"
    task.write_text("\n\n".join(p for p in parts if p) + "\n", encoding="utf-8")
    return task


def own_rules():
    own = option("rules_file", "")
    files = ([Path(own).expanduser()] if own and Path(own).expanduser().is_file() else []) + home.own_files()
    return "THE PERSON'S OWN RULES (read before you start): " + ", ".join(map(str, files)) if files else ""


def rules_part(rules, text):
    """Detailed sets are long: the model opens them by path. A profession card and its one method are short: they are given at once."""
    sets = [str(p) for _, p, _ in rules if p.parent.name != "professions"]
    cards = [n for n, p, _ in rules if p.parent.name == "professions"]
    parts = ["FIELD RULES (read before you start): " + ", ".join(sets)] if sets else []
    if cards:
        import fields
        parts += [fields.ready(n, text) for n in cards]
    return "\n\n".join(parts)


def orders(level, task="", names=(), on=""):
    if level >= HEAVY:
        looks = {x.strip().lower() for x in option("first_draft_for", "websites, 3d, presentations").split(",")} & set(names)
        how = (section("First draft") + "\n\n" if looks else "") + section("Handover")
    else:
        how = section("Alone") + ("\n" + section("Second look") if level == 2 else "")
    model = option("full_worker_model", "opus") if level == FULL else option("worker_model", "sonnet")
    if on == "fable" and level == FULL and model == "opus" and home.has("model"):
        model = on  # the person's own choice for the hardest work
    return ((how + ("" if level < HEAVY else "\n\nSUMMARY\n" + section("Summary"))).replace("{level}", str(level)).replace("{task}", str(task))
            .replace("{model}", model).replace("{checker}", "sonnet" if home.answers().get("pace") == "careful" else "haiku").replace("{stages}", str(PROMPTS / "stages.md"))
            .replace("{screenshots}", str(ROOT / "scripts/screenshot.sh")))


def missing(s):
    """What is still left to do. An empty string means every stage is done."""
    c, d = LEVELS[s["level"]], s["done"]
    runs = lambda who: [x for x in d if x[0] == who]
    if len(runs("checker")) < c["checker"]:
        return "CHECKER: start taskoutfit:checker"
    t = runs("tester")
    if not t and c["tester"]:
        return "TESTER: start taskoutfit:tester"
    if t and t[-1][1] == "errors" and len(t) < c["tester"]:
        return "TESTER found errors: fix them and start a new taskoutfit:tester for a retest"
    n = len(runs("council"))
    if n < c["council"]:
        return f"COUNCIL: {n} of {c['council']} have spoken, start the remaining taskoutfit:council"
    if c["council"]:
        if n < c["council"] * 2 - 1:  # one vote may get lost, there is a majority anyway
            return "VOTE: start three taskoutfit:council with the word VOTE and the merged list"
        last = max(i for i, x in enumerate(d) if x[0] == "council")
        if not any(x[0] == "tester" for x in d[last:]) and len(t) < c["tester"] + 1:
            return "TESTER after the council: apply what was accepted and send the result for the last test"
    return ""


class Chat:
    def __init__(self, sid):
        self.dir = STATE / "chats" / sid
        self.file = self.dir / "state.json"
        self.s = json.loads(self.file.read_text(encoding="utf-8")) if self.file.exists() else {}

    def save(self):
        self.dir.mkdir(parents=True, exist_ok=True)
        tmp = self.file.with_suffix(f".{os.getpid()}")
        tmp.write_text(json.dumps(self.s, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(self.file)


@contextlib.contextmanager
def locked(sid):
    """Agents of one stage finish at the same moment; without a lock one of their marks would be lost."""
    (STATE / "chats" / sid).mkdir(parents=True, exist_ok=True)
    with open(STATE / "chats" / sid / "lock", "w") as f:
        try:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX)
        except ImportError:  # Windows: no lock, the vote tolerates one lost mark
            pass
        yield


def journal(**row):
    with open(STATE / "journal.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": int(time.time()), **row}, ensure_ascii=False) + "\n")


def rows(name):
    try:
        return [json.loads(x) for x in (STATE / name).read_text(encoding="utf-8").splitlines()]
    except OSError:
        return []


def full_today():
    day = datetime.date.today()
    return sum(r["what"] == "start" and r["level"] == FULL and datetime.date.fromtimestamp(r["t"]) == day for r in rows("journal.jsonl"))


def tidy():
    """Remove this plugin's own files of chats untouched for KEEP_DAYS."""
    for d in (STATE / "chats").iterdir():
        if d.is_dir() and time.time() - d.stat().st_mtime > KEEP_DAYS * 86400:
            shutil.rmtree(d, ignore_errors=True)


def status(chat):
    """Setup check and statistics. No model calls."""
    ok = lambda good, text: ("✓ " if good else "✗ ") + text
    version = intake.claude_version()
    depth = os.environ.get("CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH", "")
    lines = ["taskoutfit: " + ("off everywhere" if (STATE / "off").exists() else "off in this chat" if chat.s.get("off") else "on")
             + f", mode {option('mode', 'auto')}, brief {'on' if option('brief', True) else 'off'}", "",
             ok(sys.version_info >= (3, 9), f"Python {sys.version.split()[0]} (3.9 or newer)"),
             ok(version, f"claude command: {version or 'not found; set TASKOUTFIT_CLAUDE to its full path'}")]
    if version:
        lines.append(ok(intake.signed_in(), "claude command is signed in (if not: run `claude auth login` in a terminal)"))
    if depth in ("0", "1"):
        lines.append(ok(False, f"CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH={depth}: the worker cannot start its checks, set 2 or more"))
    if os.environ.get("CLAUDE_CODE_SUBAGENT_MODEL_FORCE"):
        lines.append("! CLAUDE_CODE_SUBAGENT_MODEL_FORCE is set: the worker models chosen here are ignored")
    rules = option("rules_file", "")
    if rules:
        lines.append(ok(Path(rules).expanduser().is_file(), f"your rules: {rules}"))
    j, spent = rows("journal.jsonl"), rows("cost.jsonl")
    starts, ends = [r for r in j if r["what"] == "start"], [r for r in j if r["what"] == "end"]
    lines += ["", f"Tasks: {len(starts)}" + "".join(f", level {n}: {sum(r['level'] == n for r in starts)}" for n in LEVELS),
              f"Finished: {len(ends)}, with a stage skipped: {sum(bool(r['skipped']) for r in ends)}, sent back to a stage: {sum(r['blocks'] for r in ends)} times",
              f"Sorting and briefs: ${sum(r['usd'] or 0 for r in spent):.2f} in {len(spent)} calls (API prices; the agents' own cost is in /usage)",
              f"Data: {STATE}", "", home.report(), "",
              "No commands are needed: say \"quick draft\", \"check everything\" or \"continue\" in your own words. If you want them anyway:",
              "taskoutfit: <task>     run on this task      taskoutfit 3: <task>   choose the level, 0-4",
              "taskoutfit off memory  switch off one part, by the name in brackets above; \"on\" brings it back",
              "taskoutfit off | on    this chat             add \"everywhere\"       all chats",
              "stop                   drop the checks of the current task",
              "remember: <rule>       keep a rule for all chats",
              "taskoutfit setup       the setup questions again"]
    return "\n".join(lines)


def tell(text, **more):
    """Add a note for the chat to the person's message."""
    out({**more, "hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": text}})


NEEDS = ("simple", "ordinary", "important", "hardest")  # what a request needs; hooks/model.js has the model for each


def choose_model(chat, need=None, fresh=False):
    """How capable a model the request needs: hooks/model.js reads the decision from a file and picks the model, never one above the
    person's own. need: a place in NEEDS; None: a short remark.
    Changing the model in the middle of a chat makes the new one read the whole chat again, so a chat goes up when
    a more important request comes and comes down only after a pause, when it would be read again in any case."""
    s, file = chat.s, home.CONFIG / "taskoutfit/model" / chat.dir.name
    if not (chooses() and home.has("model")):
        s.pop("model", None)
        file.unlink(missing_ok=True)
        return
    said = file.read_text(encoding="utf-8").strip() if file.exists() else ""
    if said == "own":  # hooks/model.js: the person chose a more capable model during the chat, or the other one did not answer
        s["model"] = said
        chat.save()
        return
    now, was = time.time(), {"sonnet": "ordinary", "opus": "hardest"}.get(s.get("model"), s.get("model"))  # as version 0.8.0 wrote it
    was = NEEDS.index(was) if was in NEEDS else 0 if fresh else 3  # a chat begun without this stays on the person's model
    if need is None:
        need = max(was, 1)  # "yes, do it" can start real work
    elif was:
        need = max(need, 1)  # the least expensive model only until the first piece of work: later a question often is about the work
    if now - s.get("asked", now) < CACHED:
        need = max(need, was)
    new = NEEDS[need]
    s.update(model=new, asked=int(now))
    chat.save()
    if said == new:
        return
    home.write(file, new)
    for old in file.parent.iterdir():
        if old.name != "named" and now - old.stat().st_mtime > KEEP_DAYS * 86400:
            old.unlink(missing_ok=True)


def runs_on(chat):
    """The model the person chose for the chat: written at the start of the session and, when it changes, by hooks/model.js."""
    file = home.CONFIG / "taskoutfit/model" / f"{chat.dir.name}.on"
    return file.read_text(encoding="utf-8").strip() if file.exists() else ""


def go_on(chat):
    """A remark while a task is unfinished: remind the chat of the place, so that the person needs no commands."""
    s = chat.s
    need = missing(s) if s.get("active") and not s.get("worker") else ""
    if need and time.time() - s["t"] > OLD:
        s["active"] = False
        chat.save()
        tell(f"An earlier task in this chat was left unfinished ({need}). If the person asks to continue it, go on from there. Otherwise just answer them.")
    if need:
        tell(f"The task in this chat is not finished yet, still left: {need}. First take the person's message into account, then go on from there yourself. "
             "Do not repeat what is done and do not ask the person for commands.")
    out()


def chooses():
    """The level decides what a message gets, so an ordinary one gets nothing. Whoever asked for quality, or for choosing by hand, has the rules in every chat."""
    return option("mode", "auto") != "manual" and home.answers().get("pace") != "careful" and home.has("pipeline")


def on_session(data, sid):
    """A new, resumed or compacted chat: the person's rules. Their files are only read here; which model the chat runs on is written down."""
    if (STATE / "off").exists():
        out()
    result, rules = {}, home.session_rules(later=chooses())
    if data.get("source") in ("startup", "clear"):
        rules = "\n\n".join(x for x in (rules, resume.hint(data.get("cwd"), sid)) if x)
    if rules:
        result["hookSpecificOutput"] = {"hookEventName": "SessionStart", "additionalContext": rules}
    if data.get("source") == "startup" and not home.answers().get("asked"):
        result["systemMessage"] = "taskoutfit is installed and active. A short setup of up to three questions follows your first message."
    on = re.search("haiku|sonnet|opus|fable", str(data.get("model") or ""))
    if on and chooses() and home.has("model"):
        home.write(home.CONFIG / "taskoutfit/model" / f"{sid}.on", on[0])
    try:
        home.start_upkeep()
    except OSError:
        pass
    out(result)


def on_prompt(data, sid):
    global NOTE
    msg = (data.get("prompt") or "").strip()
    if not msg or msg[0] in "/!#" or (msg[0] in "<[" and not msg.startswith("<pasted_content")):
        out()  # commands and messages from Claude Code itself
    chat = Chat(sid)
    s, off = chat.s, STATE / "off"
    m = SWITCH.match(msg)
    if m:
        turn_off = bool(re.search(r"\boff\b|disable|выкл|откл", msg, re.I))
        if m["all"]:
            off.touch() if turn_off else off.unlink(missing_ok=True)
        else:
            s["off"] = turn_off
            chat.save()
        note = " It is still off everywhere: taskoutfit on everywhere." if not turn_off and off.exists() else ""
        say(f"taskoutfit is {'off' if turn_off else 'on'} {'in all chats' if m['all'] else 'in this chat'}.{note}")
    m = part_switch(msg)
    if m:
        part, on = m
        if on and part in home.closed():
            say(f"`{part}` is switched off by the policy of your organization and cannot be switched on here.")
        home.switch(part, on)
        connect.refresh()
        back = "" if on else f" Its data is retained; `taskoutfit on {home.NAMES[part][0]}` switches it on again."
        say(f"{home.NAMES[part][0].capitalize()}: {'on' if on else 'off'} ({home.PARTS[part]}).{back} This applies to new chats.")
    m = KEEP.match(msg)
    if m:
        path = home.remember(m[1])
        if path:
            connect.refresh()
        say(f"Saved for all new chats: {path}" if path else "This is already saved.")
    m = ONLY.match(msg)
    if m:
        say(guard.limit(STATE, sid, m[1].strip(), data.get("cwd")))
    m = USAGE.match(msg)
    if m:
        say(usage.report(m[1] or 7))
    if SWAP.match(msg):
        tell("The person wants to move to taskoutfit from another plugin, or to go back. Use the skill taskoutfit:setup now, its part \"Moving from another plugin\".")
    if SETUP.match(msg):
        home.save({**home.answers(), "asked": int(time.time())})
        tell("The person wants to change, export or remove taskoutfit. Use the skill taskoutfit:setup now and do what their message says.")
    if INFO.match(msg):
        say(status(chat))
    if STOP.match(msg):
        if s.get("active"):
            s["active"] = False
            chat.save()
        out()
    if s.get("off") or off.exists():
        (home.CONFIG / "taskoutfit/model" / sid).unlink(missing_ok=True)
        out()
    if RESUME.match(msg) and len(msg) < 200:
        tell(resume.whole(data.get("cwd"), sid))
    if not SHORT_REPLY.match(msg):
        s["request"] = msg[:1500]  # for the note that the next chat in this folder can go on from
        chat.save()
    if not home.answers().get("asked"):
        NOTE = section("First setup")
    if not home.has("pipeline"):
        choose_model(chat)
        out()

    force = FORCE.match(msg)
    text = FORCE.sub("", msg).strip()
    forced = int(force[1]) if force and force[1] else None
    reply = intake.last_reply(data.get("transcript_path"))
    if not text or forced == 0:
        choose_model(chat, fresh=not reply)
        out()
    if not force and (option("mode", "auto") == "manual" or len(text.encode()) < 12 or SHORT_REPLY.match(text)):
        choose_model(chat, fresh=not reply)
        go_on(chat)
    chat.dir.mkdir(parents=True, exist_ok=True)
    ask = lambda system, content, model, seconds: intake.ask_model(content, chat.dir, model, PROMPTS / system, seconds, STATE)

    said = []

    def pick():
        if forced is not None:
            return forced, "chosen by the person"
        said.append(labels_for(text, reply, card_names(text), ask))
        return level_of(said[0])

    def wanted():
        if not option("brief", True) or len(text) > intake.LONG:
            return False
        return intake.worth(text, reply, ask)

    failed = ""
    try:
        level, why = pick()
    except Exception as e:
        level, why = 1, f"failed: {type(e).__name__}"
        failed = f"taskoutfit could not determine the level ({type(e).__name__}); the request is processed at level 1. For a self-check send: taskoutfit status"
    need = False
    if force or level >= HEAVY:  # a brief costs more than it gives on a small job: there the chat thinks the request over itself
        try:
            need = wanted()
        except Exception:
            pass
    if why.endswith("SIMPLER"):
        need = False  # they want it quick: no long brief
        if level == 0 and s.get("active"):
            s["active"] = False
            chat.save()
            tell("The person wants to finish sooner and simpler: do not start the remaining checks, hand over what is done and say in one line what was not checked.")
    note = ""
    if forced is None:
        if force:
            level = max(level, HEAVY)
        level = min(level, max(1, option("max_level", FULL)))
        if level == FULL and full_today() >= option("full_per_day", 3):
            level, note = HEAVY, " The daily number of full checks is used up, so one level lower was taken; say so in the summary."
    pace = home.answers().get("pace")
    if (level == FULL or "CAREFUL" in why) and pace != "economical":
        needs = 3
    elif failed or level == FULL or level >= 2 and pace != "economical" or why == "no labels" or "HIGH" in why or "CAREFUL" in why:
        needs = 2
    else:
        needs = 0 if why.startswith("NONE") and not field_rules(text) else 1  # a question about medicine, law or code is not a simple one
    choose_model(chat, needs, not reply)
    if level == 0:
        go_on(chat)  # talk and trifles: no agents, no rules; an unfinished task stays active
    if level == 1 and not force and not failed and why != "no labels" and chooses():
        journal(what="alone", chat=sid, level=level, labels=why)
        go_on(chat)  # an ordinary job: the chat does it alone, rules and orders would only cost more

    brief = ""
    if need:
        content = (f"MODE: {'FOLLOW-UP' if reply else 'NEW'}\nWORKING FOLDER: {data.get('cwd', '')}\n"
                   + intake.known(text, data.get("cwd"), option("projects_dir", ""), option("rules_file", "") or str(home.PROFILE), home.skills_text())
                   + (f"LAST REPLY OF CLAUDE:\n{reply}\n\n" if reply else "") + f"MESSAGE OF THE PERSON:\n{text}")
        try:
            kind, body = intake.draft(content, ask)
        except Exception:
            kind, body = "", ""
        if kind.startswith("QUESTION") and body:
            brief = ("First learn from the person what the thing cannot be made without (use the AskUserQuestion tool if you have it), "
                     "and only then start. They may answer in any words. If you ask in text, make the last line a question ending with a question mark.\n" + body)
        elif kind.startswith("BRIEF") and body:
            task, _, notes = body.partition("---DECISIONS---")
            skill = home.skill_path(task)
            brief = ("BRIEF (expanded from the person's message; if it contradicts their words, their words win):\n" + task.strip()
                     + "\n\nDECIDED FOR THE PERSON (name the main ones in the summary):\n" + (notes.strip() or "nothing")
                     + (f"\n\nTHE PERSON'S SKILL FOR THIS (read it and work by it): {skill}" if skill else ""))
    made, task, rules = bool(brief), "", field_rules(text, said[0] if said else "")
    if level >= 2:  # whoever works or checks reads the request there: the chat does not spend its tokens on retelling it
        task = write_task(chat.dir, text, brief, rules)
        shown = brief if brief.startswith("First learn") else ""  # the chat asks the question, the brief is in the file
    else:
        shown = "\n\n".join(p for p in (brief, own_rules(), rules_part(rules, text)) if p)
    s.update(active=True, level=level, done=[], blocks=0, need="", same=0, worker=False, t=int(time.time()))
    chat.save()
    journal(what="start", chat=sid, level=level, labels=why, brief=made, fields=[n for n, _, _ in rules])
    tidy()
    extra = offer(text)
    tell(f"TASKOUTFIT, level {level} ({LEVELS[level]['name']}).{note}\n\n" + (home.work_rules() + "\n\n" if chooses() and home.work_rules() else "") + (shown + "\n\n" if shown else "")
         + orders(level, task, [n for n, _, _ in rules], runs_on(chat)) + ("\n\n" + extra if extra else ""), **({"systemMessage": failed} if failed else {}))


def refuse(chat, need):
    """Send back to a skipped stage: to the same one at most SAME times, at most MAX_BLOCKS times per task."""
    s = chat.s
    same = s.get("same", 0) + 1 if need == s.get("need") else 1
    if not need or s["blocks"] >= MAX_BLOCKS or same > SAME:
        return
    s.update(blocks=s["blocks"] + 1, need=need, same=same)
    chat.save()
    out({"decision": "block", "reason": f"taskoutfit: a stage is not done. {need}. If the agent does not start or crashed, check this yourself, "
         "finish the work and name what was not checked in the summary; do not ask the person about it."})


def on_agent(data, sid):
    m = re.search(r"^taskoutfit:(worker|checker|tester|council)$", data.get("agent_type") or "")
    if not m:
        out()
    with locked(sid):
        chat = Chat(sid)
        s = chat.s
        if not s.get("active"):
            out()
        if m[1] == "worker":
            if data.get("background_tasks"):
                out()  # its checks are still running
            refuse(chat, missing(s))
            s["worker"] = True
            chat.save()
            journal(what="worker", chat=sid, skipped=missing(s))
            out()
        said = (data.get("last_assistant_message") or "").upper()
        v = re.findall(r"VERDICT\W+(CLEAN|ERRORS)", said)
        trifles = "[MINOR]" in said and not re.search(r"\[(CRITICAL|IMPORTANT)\]", said)  # not worth a retest
        s["done"].append([m[1], "no verdict" if not v else "clean" if trifles else v[-1].lower()])
        chat.save()
        journal(what=m[1], chat=sid, verdict=s["done"][-1][1])


MODEL_TIP = ("taskoutfit: this request could be answered by {0} here, but this Claude Code does not run the part of the plugin that switches the model. "
             "Update Claude Code, or enter /model {1} yourself; /model {2} returns your model. This note appears once.")


def model_tip(path, chat):
    """Said once if the model of the chat answered although a less expensive one was chosen: modules of plugins are missing in this version or switched off."""
    seen, need = STATE / "model-named", chat.s.get("model")
    if seen.exists() or not path or need not in NEEDS[:2] or not home.answers().get("asked"):
        return {}
    try:
        with open(path, "rb") as f:
            f.seek(max(0, os.path.getsize(path) - 200_000))
            used = re.findall(rb'"model"\s*:\s*"claude-(fable|opus|sonnet)', f.read())
        used = used[-1].decode() if used else ""
        other = "sonnet" if used in ("opus", "fable") else "haiku" if used and need == "simple" and runs_on(chat) == "sonnet" else ""
        if other and not (other == "sonnet" and runs_on(chat) == "sonnet"):
            seen.touch()
            return {"systemMessage": MODEL_TIP.format(other.capitalize(), other, used)}
    except OSError:
        pass
    return {}


def on_stop(data, sid):
    with locked(sid):
        chat = Chat(sid)
        s = chat.s
        if not s.get("off"):
            try:
                resume.keep(data.get("cwd"), "Claude Code", sid, s.get("request"), data.get("last_assistant_message"))
            except OSError:
                pass
        if not s.get("active") or data.get("background_tasks"):  # an agent is still working, Claude will go on by itself
            out({} if data.get("background_tasks") else model_tip(data.get("transcript_path"), chat))
        need = missing(s)
        if need and asks_person(data.get("last_assistant_message")):
            out()
        if not s.get("worker"):
            refuse(chat, need)
        s["active"] = False
        chat.save()
        journal(what="end", chat=sid, level=s["level"], seconds=int(time.time()) - s["t"], worker=s.get("worker"),
                stages=s["done"], blocks=s["blocks"], skipped=need)


def main():
    data = json.load(sys.stdin)
    if os.environ.get("CLAUDE_CODE_ENTRYPOINT") == "sdk-cli" and not os.environ.get("TASKOUTFIT_TEST"):
        out()  # leave scripted `claude -p` runs alone
    sid = re.sub(r"[^\w-]", "", data.get("session_id") or "")
    if not sid:
        out()
    STATE.mkdir(parents=True, exist_ok=True)
    {"SessionStart": on_session, "UserPromptSubmit": on_prompt, "SubagentStop": on_agent, "Stop": on_stop}[data["hook_event_name"]](data, sid)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        out({"systemMessage": f"taskoutfit did not run ({type(e).__name__}: {str(e)[:100]}). The request is processed without it."})
