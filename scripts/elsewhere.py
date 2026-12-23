#!/usr/bin/env python3
"""taskoutfit as a plugin of Codex, Gemini CLI, Copilot, VS Code, Cursor, OpenCode, Qwen Code, Factory Droid and Antigravity.

elsewhere.py <program> start|prompt|answer|stop    called by the hooks of the program, JSON on stdin and stdout
elsewhere.py status                                what is on
elsewhere.py on|off <part>                         switch a part
elsewhere.py set --language … --pace … --work …    the answers of the setup
elsewhere.py remember "<rule>"                     keep a correction for all programs

start: the working rules; prompt: the card of the profession, chosen by the words of the message; answer: the last answer, where the program does not give it at the end;
stop: one return to work if something was made and the answer does not say what was checked.
No network and no model calls of its own. If anything here fails, the message goes through unchanged."""
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import connect, fields, home
from words import FORCE, INFO, KEEP, SETUP, SHORT_REPLY, STOP, SWITCH, asks_person, part_switch

DATA = ("TASKOUTFIT_STATE", "PLUGIN_DATA", "COPILOT_PLUGIN_DATA", "DROID_PLUGIN_DATA", "CLAUDE_PLUGIN_DATA")
CHATS = Path(next((os.environ[n] for n in DATA if os.environ.get(n)), Path.home() / ".taskoutfit/chats"))
CLAUDE_STYLE = {"codex": {}, "qwen": {}, "droid": {}, "gemini": {"prompt": "BeforeAgent"}}  # the same answers as Claude Code, other event names
OLD, KEEP_DAYS = 12 * 3600, 30
SAID = re.compile(r"✓|\b(checked|verified|tested|not checked|провер\w+|не проверено)\b", re.I)
RETURN = ("The work is not reported as complete yet: the answer does not say what was checked. Reread the request and compare the result with it point by point, "
          "open or run what the person will use, correct what is wrong. Then give the final answer with a last line that starts with ✓: what was checked and how, and what was not. "
          "If this cannot be checked here, say so in that line.")
HOOK_TEXT = re.compile(r"\A(\s*<hook_context>.*?</hook_context>)+\s*", re.S)  # Gemini CLI puts the text of the start hook before the first message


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


def rules(program):
    """The rules for a new chat, or "" if they already are in the program's own rules file."""
    if (CHATS / "off").exists():
        return ""
    file = connect.PROGRAMS.get(program, {}).get("rules")
    if file and connect.BLOCK.search(home.text(file, 1_000_000)):
        return ""
    finish = "\n" + home.rule("Elsewhere finish") if home.has("pipeline") else ""
    return connect.rules_text(script="scripts/elsewhere.py") + finish


def command(msg, chat):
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
    return home.report() if INFO.match(msg) else None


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


def on_prompt(program, sid, msg):
    """(text for the model, answer for the person instead of the model)"""
    msg, chat = msg.strip(), Chat(program, sid)
    if not msg or msg[0] in "/!#<[" or RETURN[:60] in msg:  # some programs send the return to work as a message
        return "", None
    said = command(msg, chat)
    if said:
        return "", said
    if chat.s.get("off") or (CHATS / "off").exists():
        return "", None
    if STOP.match(msg):
        chat.save(active=False)
        return "", None
    force = FORCE.match(msg)
    text = FORCE.sub("", msg).strip()
    if SETUP.match(msg) or not text or force and force[1] == "0" or not force and (len(text.encode()) < 12 or SHORT_REPLY.match(text)):
        return "", None
    makes = bool(force or fields.pick(text)) and not asks_person(text)  # something is made, not a question
    chat.save(active=makes, returned=False, text="")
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
    if event == "start":
        tidy()
        text = rules(program)
        if not text:
            return None
        if program in CLAUDE_STYLE:
            return {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}
        return {"copilot": {"additionalContext": text}, "cursor": {"additional_context": text}, "opencode": {"text": text}}.get(program) or inject(text)

    if event == "prompt":
        msg = HOOK_TEXT.sub("", str(d.get("prompt") or d.get("lastUserInput") or ""))
        if program == "antigravity":  # called before every step: once for each new message
            chat, seen = Chat(program, sid), hashlib.sha256(msg.encode()).hexdigest()[:16]
            if not msg or chat.s.get("seen") == seen:
                return None
            chat.save(seen=seen)
        text, said = on_prompt(program, sid, msg)
        if said and program in CLAUDE_STYLE:
            return {"decision": "deny" if program == "gemini" else "block", "reason": said}
        if said and program == "cursor":
            return {"continue": False, "user_message": said}
        if said:
            text = "The person spoke to the taskoutfit plugin, and it has already done what they asked. Do nothing else; tell them this in their language:\n" + said
        if program == "cursor":
            return {"continue": True}  # Cursor takes no text for the model here: the skill professional-rules is used
        if not text:
            return None
        if program in CLAUDE_STYLE:
            return {"hookSpecificOutput": {"hookEventName": CLAUDE_STYLE[program].get("prompt", "UserPromptSubmit"), "additionalContext": text}}
        if program == "copilot":
            return {"modifiedTransformedPrompt": f"{d.get('transformedPrompt') or msg}\n\n{text}"}
        return {"text": text} if program == "opencode" else inject(text)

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
    reason = on_stop(program, sid, str(said or ""))
    if not reason:
        return None
    if program == "cursor":
        return {"followup_message": reason}
    return {"decision": {"gemini": "deny", "antigravity": "continue"}.get(program, "block"), "reason": reason}


def inject(text):
    return {"injectSteps": [{"systemMessage": {"systemMessage": text}}]}


def by_hand(args):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["status", "on", "off", "set", "remember"])
    p.add_argument("value", nargs="*")
    p.add_argument("--language")
    p.add_argument("--pace", choices=list(home.PACES))
    p.add_argument("--work")
    o = p.parse_args(args)
    value = " ".join(o.value)
    if o.what == "remember":
        print(remember(value))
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
    if len(sys.argv) == 3 and sys.argv[1] in PROGRAMS and sys.argv[2] in ("start", "prompt", "answer", "stop"):
        try:
            out = answer_to(sys.argv[1], sys.argv[2], json.load(sys.stdin))
            if out:
                print(json.dumps(out, ensure_ascii=False))
        except Exception as e:  # never in the way of the person's message
            print(f"taskoutfit did not run: {type(e).__name__}: {str(e)[:100]}", file=sys.stderr)
        sys.exit(0)
    by_hand(sys.argv[1:])
