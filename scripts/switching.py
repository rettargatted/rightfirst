#!/usr/bin/env python3
"""Moving to taskoutfit from another plugin of Claude Code, and back.

switching.py look               which known plugins are installed, what replaces their functions, what has no replacement
switching.py off <plugin> …     switches these plugins off after the person's yes; nothing is deleted
switching.py back               switches on again what `off` switched off
switching.py table              the tables of docs/SWITCHING.md"""
import json, shutil, subprocess, sys, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import home

RECORD = home.HOME / "switched.json"
# plugin: (address, [(what was used there, what to write or expect here)], what taskoutfit does not have)
KNOWN = {
    "superpowers": ("https://github.com/obra/superpowers", [
        ("brainstorming, a design before the code", "by itself for a short request for something new; or `taskoutfit 3: <task>`"),
        ("writing and executing plans", "`make a plan for …`, the skill plan; the plan continues in later chats"),
        ("test-driven development", "`write the test first: …`, the method Test first"),
        ("systematic debugging", "by itself for an error in code"),
        ("code review, verification before completion", "`review my changes`; the check before completion is always on")],
        "separate working copies (git worktrees) for every task; Claude Code has them itself: `claude --worktree`"),
    "gstack": ("https://github.com/garrytan/gstack", [
        ("/careful, the guard of destructive commands", "always on; `taskoutfit off guard` switches it off"),
        ("/freeze, /unfreeze", "`taskoutfit only <folder>`, `taskoutfit only off`"),
        ("/review, /qa, /ship", "`review my changes`, `test this as a user`, `prepare the release`"),
        ("/office-hours, plan reviews", "`make a plan for …`, then `taskoutfit 4: review this plan`")],
        "its own browser, deployment to servers and design generation"),
    "oh-my-claudecode": ("https://github.com/Yeachan-Heo/oh-my-claudecode", [
        ("autopilot, ralph: work until it is verified", "`taskoutfit 3: <task>` or `taskoutfit 4: <task>`"),
        ("deep-interview", "questions are asked by themselves when a task cannot be done without the answer"),
        ("model routing", "always on; `taskoutfit off model` switches it off"),
        ("ultrawork, teams", "level 3 and 4 give the work to separate agents")],
        "teams of many parallel agents and questions to Codex or Gemini from inside Claude Code"),
    "ecc": ("https://github.com/affaan-m/ECC", [
        ("/plan, /code-review, /tdd", "`make a plan for …`, `review my changes`, `write the test first: …`"),
        ("rules for languages and roles", "the card of the profession comes with the request"),
        ("instincts, learning", "`remember: <rule>`; corrections apply in later chats and other programs"),
        ("session save and resume", "`continue the last chat`")],
        "its large collection of narrow skills; a separate skill can stay installed next to taskoutfit"),
    "claude-mem": ("https://github.com/thedotmack/claude-mem", [
        ("context of the previous session", "one line at the start of a chat; `continue the last chat` for its last request and the end of the answer"),
        ("saved preferences", "`remember: <rule>`")],
        "a searchable history of all chats. If you use the search, keep claude-mem: the two do not get in each other's way"),
    "ponytail": ("https://github.com/DietrichGebert/ponytail", [
        ("the simplest solution", "part of the standard for code; `simplify this code` for what exists"),
        ("/ponytail-review, /ponytail-audit", "`review my changes`, `audit this project`"),
        ("the cost of the work", "`taskoutfit usage`")],
        "the band with the cost above the prompt"),
    "caveman": ("https://github.com/JuliusBrussee/caveman", [
        ("short answers", "part of the working rules; stronger with the pace `economical`"),
        ("shorter output of commands", "always on for tests, builds and installers"),
        ("choice of the model", "always on; `taskoutfit off model` switches it off")],
        "compression of files, web pages and diffs, answers in fragments"),
    "humanizer": ("https://github.com/blader/humanizer", [
        ("removing the signs of machine text", "by itself for texts, the standard for texts")], ""),
    "impeccable": ("https://github.com/pbakaus/impeccable", [
        ("design rules for pages", "by itself for websites and apps, with measuring in the browser"),
        ("critique, audit, polish", "`review the design of this page`, `check accessibility`")],
        "changing a page live in the browser; it can stay installed next to taskoutfit"),
    "agent-skills": ("https://github.com/addyosmani/agent-skills", [
        ("/spec, /plan, /build", "`write a specification for …`, `make a plan for …`"),
        ("/test, /review, /code-simplify", "`write the test first: …`, `review my changes`, `simplify this code`"),
        ("/ship", "`prepare the release`")], ""),
    "compound-engineering": ("https://github.com/EveryInc/compound-engineering-plugin", [
        ("plan, work, review", "`make a plan for …`, then the work; the check is always on"),
        ("compound: keeping what was learned", "`remember: <rule>`, or a correction in ordinary words")],
        "its set of narrow reviewers, each a separate agent"),
    "planning-with-files": ("https://github.com/OthmanAdi/planning-with-files", [
        ("the plan, findings and progress in files", "`make a plan for …`: PLAN.md in the project"),
        ("going on after a break", "`continue the last chat`")], ""),
}


def installed():
    """{plugin with its marketplace: is it on} from the files of Claude Code; they are only read."""
    on = home.data(home.CONFIG / "settings.json").get("enabledPlugins")
    found = home.data(home.CONFIG / "plugins/installed_plugins.json").get("plugins")
    return {key: bool((on if isinstance(on, dict) else {}).get(key)) for key in (found if isinstance(found, dict) else {}) if key.split("@")[0] in KNOWN}


def lines(name):
    _, pairs, lacks = KNOWN[name]
    return [f"  {there}  ->  {here}" for there, here in pairs] + ([f"  Not in taskoutfit: {lacks}"] if lacks else [])


def look():
    found = installed()
    out = []
    for key, on in found.items():
        out += [f"{key} ({'on' if on else 'off'})"] + lines(key.split("@")[0])
    back = home.data(RECORD).get("off")
    if back:
        out.append("Switched off earlier, `back` returns: " + ", ".join(back))
    return "\n".join(out) or "None of the plugins known to this script is installed. What replaces what: docs/SWITCHING.md"


def claude(*args):
    program = shutil.which("claude")
    if not program:
        return "the command claude was not found"
    r = subprocess.run([program, "plugin", *args], capture_output=True, text=True, timeout=60)
    return "" if r.returncode == 0 else (r.stderr or r.stdout).strip()[-300:] or f"exit code {r.returncode}"


def turn(keys, on):
    """Each change is written down at once, so that a failure in the middle loses nothing."""
    out = []
    for key in keys:
        error = claude("enable" if on else "disable", key)
        if error:
            out.append(f"! {key}: not changed. {error}")
            continue
        old = [k for k in home.data(RECORD).get("off", []) if k != key]
        home.write(RECORD, json.dumps({"off": old if on else old + [key], "t": int(time.time())}, indent=1))
        out.append(f"{key}: {'on' if on else 'off'}")
    return out


def main(args):
    what, names = (args or ["look"])[0], args[1:]
    if what == "look":
        return look()
    if what == "table":
        return table()
    if what == "back":
        off = home.data(RECORD).get("off") or []
        return "\n".join(turn(off, True) + ["This applies to new chats."]) if off else "Nothing was switched off by this script."
    if what == "off" and names:
        found = installed()
        keys = [k for k in found if found[k] and (k in names or k.split("@")[0] in names)]
        missing = [n for n in names if not any(n in (k, k.split("@")[0]) for k in keys)]
        out = turn(keys, False) + [f"! {n}: not installed, already off or not in the list of this script" for n in missing]
        return "\n".join(out + ["Nothing was deleted. `back` switches them on again. This applies to new chats."])
    sys.exit(__doc__)


def table():
    out = []
    for name, (address, pairs, lacks) in KNOWN.items():
        out += [f"### [{name}]({address})", "", "| There | Here |", "|---|---|"] + [f"| {a} | {b} |" for a, b in pairs] + ([f"\nNot in taskoutfit: {lacks}."] if lacks else []) + [""]
    return "\n".join(out).strip()


if __name__ == "__main__":
    print(main(sys.argv[1:]))
