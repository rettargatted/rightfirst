#!/usr/bin/env python3
"""taskoutfit as a plugin of Codex, Gemini CLI, Copilot, VS Code, Cursor, OpenCode, Qwen Code, Factory Droid and Antigravity.

elsewhere.py <program> start|prompt|answer|stop|before|after|model    called by the hooks of the program, JSON on stdin and stdout
elsewhere.py status                                what is on
elsewhere.py on|off <part>                         switch a part
elsewhere.py set --language … --pace … --work …    the answers of the setup
elsewhere.py remember "<rule>"                     keep a correction for all programs
elsewhere.py usage [days]                          what Claude Code used on this computer

start: the working rules; prompt: the card of the profession, chosen by the words of the message; answer: the last answer, where the program does not give it at the end;
stop: one return to work if something was made and the answer does not say what was checked;
before, after: a tool of the model, see guard.py; model: a less expensive model for a simple question, where the program lets a plugin choose it.
No network and no model calls of its own. If anything here fails, the message goes through unchanged."""
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import connect, fields, guard, home, resume, usage
from words import FORCE, INFO, KEEP, ONLY, RESUME, SETUP, SHORT_REPLY, STOP, SWITCH, USAGE, asks_person, part_switch

DATA = ("TASKOUTFIT_STATE", "PLUGIN_DATA", "COPILOT_PLUGIN_DATA", "DROID_PLUGIN_DATA", "CLAUDE_PLUGIN_DATA")
CHATS = Path(next((os.environ[n] for n in DATA if os.environ.get(n)), Path.home() / ".taskoutfit/chats"))
CLAUDE_STYLE = {"codex": {}, "qwen": {}, "droid": {}, "gemini": {"prompt": "BeforeAgent"}}  # the same answers as Claude Code, other event names
OLD, KEEP_DAYS = 12 * 3600, 30
SAID = re.compile(r"✓|\b(checked|verified|tested|not checked|провер\w+|не проверено)\b", re.I)
RETURN = ("The work is not reported as complete yet: the answer does not say what was checked. Reread the request and compare the result with it point by point, "
          "open or run what the person will use, correct what is wrong. Then give the final answer with a last line that starts with ✓: what was checked and how, and what was not. "
          "If this cannot be checked here, say so in that line.")
HOOK_TEXT = re.compile(r"\A(\s*<hook_context>.*?</hook_context>)+\s*", re.S)  # Gemini CLI puts the text of the start hook before the first message

ASKS = ("copilot", "cursor", "antigravity", "qwen")  # here a plugin can have the program ask the person; elsewhere the command is refused and goes through after their yes
YES = re.compile(r"^(?:yes|yep|sure|ok|okay|go ahead|do it|confirm\w*|agreed|да|ага|ок|давай|делай|удаляй|удали|подтверждаю|соглас\w+|разрешаю|можно)\b(?!.*\b(?:not|don'?t|no|не|нет|но|but)\b)", re.I | re.S)
YES_HOURS = 1
NAMES = {"copilot": "GitHub Copilot", "cursor": "Cursor", "opencode": "OpenCode", "antigravity": "Antigravity", "codex": "Codex", "qwen": "Qwen Code", "droid": "Factory Droid", "gemini": "Gemini CLI"}
MODEL = {  # who chooses the model in each program
    "gemini": "simple questions go from a Pro model to Flash by themselves; everything else keeps your model.",
    "opencode": "simple questions go to a less expensive model of the same provider by themselves; everything else keeps your model.",
    "copilot": "a plugin cannot choose it here. Nearest replacement: choose Auto in the list of models, Copilot then selects one for each request.",
    "cursor": "a plugin cannot choose it here. Nearest replacement: choose Auto in the list of models.",
    "codex": "a plugin cannot choose it here. Nearest replacement: /model for the chat, and default_subagent_model in the section [agents] of ~/.codex/config.toml for the work Codex gives to agents.",
    "qwen": "a plugin cannot choose it for a message here. The agents that check run on your fast model: set it with /model --fast. For the chat use /model.",
    "droid": "a plugin cannot choose it here. Nearest replacement: /settings, Subagents, where Droid selects the model by complexity; /model for the chat.",
    "antigravity": "a plugin cannot choose it for a message here. The agents that check run on Flash; for the chat choose the model in its list.",
}
CAREFUL = re.compile(r"\b(?:carefully|thorough\w*|important|legal|lawsuit|contract|tax\w*|medic\w*|health|dos(?:e|age)|symptom\w*|invest\w*|loan|mortgage|security|production|внимательно|тщательно|важн\w+|полн\w+ проверк\w+"
                     r"|юридич\w+|договор\w*|суд\w*|налог\w*|лекарств\w*|здоровь\w*|симптом\w*|доз\w+|кредит\w*|инвест\w*|ипотек\w*|безопасност\w*)\b", re.I)
WORK = re.compile(r"[/\\]\w|\w\.(?:py|js|ts|tsx|jsx|go|rs|java|c|cpp|rb|php|swift|kt|css|html|json|ya?ml|toml|md|sql|sh)\b|`|\b(?:code|file|folder|bug|error|test|function|fix|build|make|write|create|add|change|refactor|deploy|run"
                  r"|код\w*|файл\w*|папк\w*|ошибк\w*|тест\w*|функци\w*|исправь|почини|сделай|напиши|создай|добавь|измени|запусти|удали)\b", re.I)
QUESTION = re.compile(r"^(?:what|who|when|where|which|why|how|is|are|does|do|can|explain|translate|что|кто|когда|где|какой|какая|какие|почему|зачем|как|сколько|объясни|переведи|чем)\b", re.I)
NEEDS = ("simple", "ordinary", "important")


class Chat:
    def __init__(self, program, sid):
        self.path = CHATS / f"{program}-{re.sub(r'[^A-Za-z0-9_-]', '', sid)[:80] or 'chat'}.json"
        self.s = home.data(self.path)

    def save(self, **new):
        self.s.update(new, t=int(time.time()))
        home.write(self.path, json.dumps(self.s, ensure_ascii=False))


def tidy():
    for f in CHATS.glob("*-*.json"):
        if time.time() - f.stat().st_mtime > KEEP_DAYS * 86400:
            f.unlink()
    for f in (CHATS / "only").glob("*"):
        if time.time() - f.stat().st_mtime > KEEP_DAYS * 86400:
            f.unlink()


def rules(program):
    """The rules for a new chat, or "" if they already are in the program's own rules file."""
    if (CHATS / "off").exists():
        return ""
    file = connect.PROGRAMS.get(program, {}).get("rules")
    if file and connect.BLOCK.search(home.text(file, 1_000_000)):
        return ""
    finish = "\n" + home.rule("Elsewhere finish") if home.has("pipeline") else ""
    return connect.rules_text(script="scripts/elsewhere.py") + finish


def command(program, sid, msg, chat, cwd):
    """What the person says to taskoutfit itself: the answer, or None."""
    m = SWITCH.match(msg)
    if m:
        off, everywhere = bool(re.search(r"\boff\b|disable|выкл|откл", msg, re.I)), CHATS / "off"
        if m["all"] and off:
            home.write(everywhere, "")
        elif m["all"]:
            everywhere.unlink() if everywhere.exists() else None
        else:
            chat.save(off=off)
        note = " It is still off everywhere: taskoutfit on everywhere." if not off and everywhere.exists() else ""
        return f"taskoutfit is {'off' if off else 'on'} {'in all chats' if m['all'] else 'in this chat'}.{note}"
    m = part_switch(msg)
    if m:
        return switch(*m)
    m = KEEP.match(msg)
    if m:
        return remember(m[1])
    m = ONLY.match(msg)
    if m:
        return guard.limit(CHATS, sid, m[1].strip(), cwd)
    m = USAGE.match(msg)
    if m:
        return usage.report(m[1] or 7)
    return f"{home.report()}\nChoice of the model in {NAMES[program]}: {MODEL[program]}" if INFO.match(msg) else None


def need(text, forced):
    """What the message needs, by its words alone. In doubt the model of the person stays."""
    if forced or CAREFUL.search(text):
        return "important"
    question = QUESTION.match(text) or text.rstrip().endswith("?")
    return "simple" if question and len(text) < 400 and not WORK.search(text) and not fields.pick(text) and not fields.profession(text) else "ordinary"


def raise_need(s, new):
    """A chat goes up at once and comes down only after an hour's pause: a change of the model in the middle would throw away what is cached."""
    old = s.get("need") if time.time() - s.get("t", 0) < 3600 else None
    return max(old or "simple", new, key=NEEDS.index)


def refresh():
    """Programs connected with install.py hold a copy of the rules: the installed taskoutfit renews it, this package has no parts for that."""
    d = connect.known()
    scripts = Path(d["app"] or "") / "scripts"
    if d["programs"] and d["app"] and (scripts / "connect.py").is_file():
        try:
            subprocess.run([sys.executable, "-c", "import connect; connect.refresh()"], cwd=scripts, capture_output=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            pass


def switch(part, on):
    home.switch(part, on)
    refresh()
    return f"{home.NAMES[part][0].capitalize()}: {'on' if on else 'off'} ({home.PARTS[part]}). This applies to new chats."


def remember(line):
    path = home.remember(line)
    if path:
        refresh()
    return f"Saved for all new chats: {path}" if path else "This is already saved."


def card(msg):
    """The rules for this message: the card and one method as text, a detailed set by its path."""
    if not home.has("fields"):
        return ""
    sets = [str(fields.HERE / f["file"]) for f in fields.pick(msg)]
    who = fields.profession(msg)
    return "\n\n".join((["FIELD RULES (read before you start): " + ", ".join(sets)] if sets else []) + ([fields.ready(who["name"], msg)] if who else []))


def on_prompt(program, sid, msg, cwd=""):
    """(text for the model, answer for the person instead of the model)"""
    msg, chat = msg.strip(), Chat(program, sid)
    if not msg or msg[0] in "/!#<[" or RETURN[:60] in msg:  # some programs send the return to work as a message
        return "", None
    said = command(program, sid, msg, chat, cwd)
    if said:
        return "", said
    if chat.s.get("off") or (CHATS / "off").exists():
        return "", None
    if chat.s.get("held") and len(msg) < 120:  # the answer to the question about a held command
        chat.save(held="", **({"free": chat.s["held"], "freed": int(time.time())} if YES.match(msg) else {}))
    if STOP.match(msg):
        chat.save(active=False)
        return "", None
    if RESUME.match(msg) and len(msg) < 200:
        return resume.whole(cwd, sid), None
    force = FORCE.match(msg)
    text = FORCE.sub("", msg).strip()
    if SETUP.match(msg) or not text or force and force[1] == "0" or not force and (len(text.encode()) < 12 or SHORT_REPLY.match(text)):
        return "", None
    makes = bool(force or fields.pick(text)) and not asks_person(text)  # something is made, not a question
    chat.save(active=makes, returned=False, text="", request=text[:1500], need=raise_need(chat.s, need(text, bool(force))))
    if program == "opencode":  # it does not tell a plugin the end of an answer
        resume.keep(cwd, NAMES[program], sid, text, "")
    return card(text), None


def on_stop(program, sid, answer):
    """The reason to go on working, or "". At most once for a request."""
    chat = Chat(program, sid)
    s = chat.s
    if not s.get("active") or s.get("returned") or s.get("off") or (CHATS / "off").exists() or not home.has("pipeline"):
        return ""
    answer = answer or s.get("text") or ""
    if not answer.strip() or time.time() - s.get("t", 0) > OLD or asks_person(answer):
        return ""
    chat.save(active=False, returned=True)
    return "" if SAID.search(answer) else RETURN


def before(program, sid, tool, args, cwd):
    """("ask" or "deny", the reason) or None."""
    if (CHATS / "off").exists():
        return None
    found = guard.before(CHATS, sid, tool, args, cwd)
    if not found:
        return None
    what, why, line = found
    chat = Chat(program, sid)
    if chat.s.get("off"):
        return None
    if what == "deny":
        return "deny", why
    if program in ASKS:
        return "ask", guard.ASK.format(why)
    mark = hashlib.sha256(line.strip().encode()).hexdigest()[:16]
    if chat.s.get("free") == mark and time.time() - chat.s.get("freed", 0) < YES_HOURS * 3600:
        chat.save(free="")  # one yes, one run
        return None
    chat.save(held=mark)
    return "deny", guard.WAIT.format(why)


def tool_call(program, d):
    """(tool, its arguments, folder) from the names each program uses."""
    call = d.get("toolCall") if isinstance(d.get("toolCall"), dict) else {}
    tool = d.get("tool_name") or d.get("toolName") or call.get("name") or d.get("tool") or ("Shell" if d.get("command") else "")
    args = next((x for x in (d.get("tool_input"), d.get("toolArgs"), call.get("args"), d.get("args")) if x), {"command": d.get("command")})
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except ValueError:
            args = {"command": args}
    return str(tool), args if isinstance(args, dict) else {}, folder(d)


def folder(d):
    many = d.get("workspacePaths") or d.get("workspace_roots") or []
    return str(d.get("cwd") or (many[0] if isinstance(many, list) and many else "") or "")


def output_of(d):
    """The text a tool returned."""
    r = next((d[k] for k in ("tool_response", "toolResult", "tool_result", "result", "output") if d.get(k)), "")
    for _ in range(2):
        if isinstance(r, dict):
            r = next((r[k] for k in ("llmContent", "textResultForLlm", "stdout", "output", "content") if r.get(k)), "")
    return r if isinstance(r, str) else ""


def last_answer(path):
    """The answer to the latest message in a JSON Lines transcript. The formats differ and are not documented, so an unknown one gives "".
    A program may write the answer down a moment after it calls the hook, so an answer that is not there yet is waited for."""
    for wait in (0, 0.2, 0.4, 0.8) if path else ():
        time.sleep(wait)
        said = read_answer(path)
        if said is not None:
            return said
    return ""


def read_answer(path):
    """None: not written yet, the last thing there is a message of the person or nothing at all."""
    try:
        with open(Path(path).expanduser(), "rb") as f:
            f.seek(max(0, f.seek(0, 2) - 400_000))
            lines = f.read().decode("utf-8", "ignore").splitlines()
    except (OSError, TypeError, ValueError):
        return None
    for line in reversed(lines):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if not isinstance(d, dict):
            continue
        inner = next((d[k] for k in ("message", "data") if isinstance(d.get(k), dict)), d)
        who = " ".join(str(x.get(k, "")).lower() for x in (d, inner) for k in ("role", "type"))
        body = inner.get("content") or inner.get("text") or ""
        if isinstance(body, list):  # results of tools have no text of their own here
            body = "\n".join(str(b.get("text") or "") for b in body if isinstance(b, dict))
        if not isinstance(body, str) or not body.strip():
            continue
        if "assistant" in who:
            return body
        if "user" in who:
            return None
    return None


def answer_to(program, event, d):
    """The JSON the program expects, or None for "nothing to add"."""
    sid = str(next((d[k] for k in ("session_id", "sessionId", "conversation_id", "conversationId", "sessionID") if d.get(k)), ""))
    if event == "before":
        tool, args, cwd = tool_call(program, d)
        found = before(program, sid, tool, args, cwd)
        if not found:
            return None
        what, why = found
        if program == "cursor":
            return {"permission": what, "user_message": why, "agent_message": why}
        if program in ("gemini", "antigravity", "opencode"):
            return {"decision": what, "reason": why}
        said = {"permissionDecision": what, "permissionDecisionReason": why}
        nested = {"hookSpecificOutput": {"hookEventName": "PreToolUse", **said}}
        return {**said, **nested} if program == "copilot" else nested  # the chat of VS Code reads the second form

    if event == "after":
        tool, args, _ = tool_call(program, d)
        short = "" if (CHATS / "off").exists() else guard.after(tool, args, output_of(d))
        if not short or Chat(program, sid).s.get("off"):
            return None
        return {"copilot": {"modifiedResult": {"resultType": "success", "textResultForLlm": short}}, "codex": {"decision": "block", "reason": short},
                "gemini": {"decision": "deny", "reason": short}, "antigravity": {"overwriteResult": short}, "opencode": {"text": short},
                "qwen": {"hookSpecificOutput": {"hookEventName": "PostToolUse", "updatedToolOutput": {"llmContent": short}}}}.get(program)

    if event == "model":  # Gemini CLI, before every request to the model
        now = str((d.get("llm_request") or {}).get("model") or "")
        s = Chat(program, sid).s
        if "pro" not in now.split("-") or s.get("need") != "simple" or s.get("off") or (CHATS / "off").exists() or not home.has("model"):
            return None
        return {"hookSpecificOutput": {"hookEventName": "BeforeModel", "llm_request": {"model": "flash"}}}

    if event == "start":
        tidy()
        text = rules(program)
        if text and d.get("source", "startup") in ("startup", "clear", "new"):
            text = "\n\n".join(x for x in (text, resume.hint(folder(d), sid)) if x)
        if not text:
            return None
        if program in CLAUDE_STYLE:
            return {**first_note(program), "hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}
        return {"copilot": {"additionalContext": text}, "cursor": {"additional_context": text}, "opencode": {"text": text}}.get(program) or inject(text)

    if event == "prompt":
        msg = HOOK_TEXT.sub("", str(d.get("prompt") or d.get("lastUserInput") or ""))
        if program == "antigravity":  # called before every step: once for each new message
            chat, seen = Chat(program, sid), hashlib.sha256(msg.encode()).hexdigest()[:16]
            if not msg or chat.s.get("seen") == seen:
                return None
            chat.save(seen=seen)
        text, said = on_prompt(program, sid, msg, folder(d))
        if said and program in CLAUDE_STYLE:
            return {"decision": "deny" if program == "gemini" else "block", "reason": said}
        if said and program == "cursor":
            return {"continue": False, "user_message": said}
        if said:
            text = "The person spoke to the taskoutfit plugin, and it has already done what they asked. Do nothing else; tell them this in their language:\n" + said
        if program == "cursor":
            return {"continue": True}  # Cursor takes no text for the model here: the skill professional-rules is used
        if program == "opencode":
            s = Chat(program, sid).s
            choose = home.has("model") and not s.get("off") and not (CHATS / "off").exists()
            return {"text": text, "need": s.get("need", "") if choose else "", "economical": home.answers().get("pace") == "economical"}
        if not text:
            return None
        if program in CLAUDE_STYLE:
            return {"hookSpecificOutput": {"hookEventName": CLAUDE_STYLE[program].get("prompt", "UserPromptSubmit"), "additionalContext": text}}
        if program == "copilot":
            return {"modifiedTransformedPrompt": f"{d.get('transformedPrompt') or msg}\n\n{text}"}
        return inject(text)

    if event == "answer":
        chat = Chat(program, sid)
        if chat.s.get("active"):
            chat.save(text=str(d.get("text") or "")[-4000:])
        return None

    if d.get("stop_hook_active") or d.get("stopHookActive") or d.get("loop_count") or d.get("continuationActive"):
        return None
    if d.get("status", "completed") != "completed" or d.get("terminationReason", "NO_TOOL_CALL") != "NO_TOOL_CALL" or d.get("fullyIdle") is False:
        return None  # interrupted, failed or still at work
    said = d.get("last_assistant_message") or d.get("prompt_response") or last_answer(d.get("transcript_path") or d.get("transcriptPath"))
    s = Chat(program, sid).s
    if not s.get("off") and not (CHATS / "off").exists():
        try:
            resume.keep(folder(d), NAMES[program], sid, s.get("request"), str(said or s.get("text") or ""))
        except OSError:
            pass
    reason = on_stop(program, sid, str(said or ""))
    if not reason:
        return None
    if program == "cursor":
        return {"followup_message": reason}
    return {"decision": {"gemini": "deny", "antigravity": "continue"}.get(program, "block"), "reason": reason}


def first_note(program):
    """Codex shows the person a line at the start of a chat: said once, who chooses the model."""
    seen = CHATS / "model-note"
    if program != "codex" or seen.exists():
        return {}
    home.write(seen, "")
    return {"systemMessage": f"taskoutfit is active. Choice of the model: {MODEL[program]} The commands: taskoutfit help"}


def inject(text):
    return {"injectSteps": [{"systemMessage": {"systemMessage": text}}]}


def by_hand(args):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["status", "on", "off", "set", "remember", "usage"])
    p.add_argument("value", nargs="*")
    p.add_argument("--language")
    p.add_argument("--pace", choices=list(home.PACES))
    p.add_argument("--work")
    o = p.parse_args(args)
    value = " ".join(o.value)
    if o.what == "remember":
        print(remember(value))
    elif o.what == "usage":
        print(usage.report(value if value.isdigit() else 7))
    elif o.what in ("on", "off"):
        part = home.part_named(value)
        if not part:
            sys.exit("Unknown part. Parts: " + ", ".join(n[0] for n in home.NAMES.values()))
        print(switch(part, o.what == "on"))
    else:
        if o.what == "set":
            new = {"language": o.language, "pace": o.pace, "work": [w.strip() for w in (o.work or "").split(",") if w.strip()]}
            home.save({**home.answers(), **{k: v for k, v in new.items() if v}, "done": int(time.time()), "asked": int(time.time())})
            refresh()
        print(home.report())


PROGRAMS = (*CLAUDE_STYLE, "copilot", "cursor", "opencode", "antigravity")

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] in PROGRAMS and sys.argv[2] in ("start", "prompt", "answer", "stop", "before", "after", "model"):
        try:
            out = answer_to(sys.argv[1], sys.argv[2], json.load(sys.stdin))
            if out:
                print(json.dumps(out, ensure_ascii=False))
        except Exception as e:  # never in the way of the person's message
            print(f"taskoutfit did not run: {type(e).__name__}: {str(e)[:100]}", file=sys.stderr)
        sys.exit(0)
    by_hand(sys.argv[1:])
