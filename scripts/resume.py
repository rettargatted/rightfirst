"""Where a chat stopped, for the next chat in the same folder. No model takes part: the last request and the end of the last answer are kept as they are.
One small file per folder on this computer, shared by all programs with taskoutfit; removed after 30 days."""
import hashlib, os, re, time
from pathlib import Path

import home

NOTES = home.HOME / "last"
KEEP_DAYS, CHATS = 30, 3


def file(cwd):
    real = os.path.realpath(cwd)
    name = re.sub(r"[^\w-]", "", Path(real).name)[:30] or "folder"
    return NOTES / f"{name}-{hashlib.sha256(real.encode()).hexdigest()[:10]}.json"


def keep(cwd, program, sid, request, answer):
    """Called when an answer is finished. The latest chats of a folder stay, each with its last request."""
    if not cwd or not (request or "").strip() or not home.has("resume"):
        return
    path = file(cwd)
    old = [c for c in home.data(path).get("chats", []) if isinstance(c, dict) and c.get("chat") != sid]
    new = {"chat": sid, "program": program, "t": int(time.time()), "request": request.strip()[:1500], "answer": (answer or "").strip()[-2500:]}
    home.write(path, home.json.dumps({"folder": os.path.realpath(cwd), "chats": [new] + old[:CHATS - 1]}, ensure_ascii=False, indent=1))
    path.chmod(0o600)
    for f in NOTES.glob("*.json"):
        if time.time() - f.stat().st_mtime > KEEP_DAYS * 86400:
            f.unlink()


def last(cwd, sid):
    """The latest other chat in this folder, or None."""
    if not cwd or not home.has("resume"):
        return None
    return next((c for c in home.data(file(cwd)).get("chats", []) if isinstance(c, dict) and c.get("chat") != sid and time.time() - c.get("t", 0) < KEEP_DAYS * 86400), None)


def hint(cwd, sid):
    """One line at the start of a chat."""
    c = last(cwd, sid)
    if not c:
        return ""
    asked = re.sub(r"\s+", " ", c["request"])[:140]
    return (f"The previous chat in this folder ({time.strftime('%Y-%m-%d %H:%M', time.localtime(c['t']))}, {c['program']}) ended with the request \"{asked}\". "
            f"Only if the person refers to that work, read where it stopped: {file(cwd)}")


def whole(cwd, sid):
    """For "continue the last chat"."""
    c = last(cwd, sid)
    if not c:
        return "The person wants to continue the previous chat, but taskoutfit has no note about one in this folder. Say so, look at the state of the folder and ask what to continue."
    return (f"The person wants to continue the previous chat in this folder ({time.strftime('%Y-%m-%d %H:%M', time.localtime(c['t']))}, {c['program']}).\n\n"
            f"THEIR LAST REQUEST THERE:\n{c['request']}\n\nEND OF THE ANSWER:\n{c['answer'] or 'not known'}\n\n"
            "Look at the present state of the files first, they may have changed since. Then say in one line what is done and what comes next, and go on with it.")
