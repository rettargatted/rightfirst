#!/usr/bin/env python3
"""First setup and upkeep of taskoutfit. No model calls and no network.

setup.py start                     what to do, for Claude, together with `look`
setup.py look                      what is already on this computer
setup.py apply [options]           save the answers, switch the parts, check them
    --language "Spanish"  --pace economical|balanced|careful  --work "websites, letters"
    --projects <folder>   --on part,part   --off part,part
setup.py check                     what is on
setup.py connect <program,...>     add the rules and skills to copilot, codex, gemini, opencode, cursor
    --project <folder>             or to a repository, for a whole team and without anything personal
setup.py disconnect <program,...>  take them out again; "all" for every one
setup.py remember "<rule>" [--topic design]   keep a correction, for all connected programs
setup.py backup                    copy the Claude settings now
setup.py export <folder>           copy the skills for other agents, usually to ~/.agents/skills
setup.py rules                     print the working rules, to paste into the rules file of another agent
setup.py chat <folder>             for chats on websites: short rules to paste and skills to upload
setup.py team <folder>             ready settings files for a company, with the version pinned
setup.py reset                     forget the answers, back to defaults
setup.py remove [--yes]            show, and with --yes delete, everything taskoutfit keeps about you"""
import argparse, locale, os, re, shutil, subprocess, sys, time, zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import connect, home, improve, intake

TWINS = {  # skills that do the same: the person's own one stays, ours is switched off
    "plan": r"^(superpowers:)?(brainstorming|writing-plans)$|^speckit",
    "prompt": r"(^|:)prompt-(master|engineer\w*|optimizer|improver)$",
}
PROFILE = """# My preferences

<!-- Free text, one line each. taskoutfit reads it at the start of every chat. Lines that start with # are ignored. For example:
Save documents in ~/Documents/claude. -->
"""


def language():
    own = home.data(home.CONFIG / "settings.json").get("language")
    if own:
        return f"{own} (from your Claude settings)"
    code = ""
    if sys.platform == "darwin":
        try:
            code = subprocess.run(["defaults", "read", "-g", "AppleLocale"], capture_output=True, text=True, timeout=5).stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            pass
    return f"{code or os.environ.get('LANG') or locale.getlocale()[0] or 'unknown'} (from the system)"


def twins(skills):
    return {part: [n for n in skills if re.search(rx, n)] for part, rx in TWINS.items() if any(re.search(rx, n) for n in skills)}


def look():
    s, skills = home.data(home.CONFIG / "settings.json"), home.find_skills()
    rules = home.text(home.CONFIG / "CLAUDE.md", 1_000_000)
    hooks = s.get("hooks")
    version = intake.claude_version()
    print(f"ALREADY HERE\nLanguage: {language()}\n"
          f"Own rules (CLAUDE.md): {f'{len(rules)} characters; they take precedence over the rules of taskoutfit' if rules else 'none'}\n"
          f"Own hooks: {', '.join(hooks) if isinstance(hooks, dict) and hooks else 'none'}\n"
          f"Own skills: {len(skills)}{': ' + ', '.join(list(skills)[:30]) if skills else ''}\n"
          f"Python: {sys.version.split()[0]}\nclaude command: {version or 'NOT FOUND'}"
          + ("" if not version else ", signed in" if intake.signed_in() else ", NOT SIGNED IN: levels and briefs will not work until the person runs `claude auth login` in a terminal once"))
    for part, names in twins(skills).items():
        print(f"Does the same as our part `{part}`: {', '.join(names)}. The existing one is kept; our part is switched off unless the person decides otherwise.")
    if isinstance(hooks, dict) and "UserPromptSubmit" in hooks:
        print("Another program also reads every message. If it rewrites requests too, suggest --off brief.")
    print("\nOTHER AI PROGRAMS\n" + connect.report())
    if home.answers().get("done"):
        print("\nSETUP WAS DONE BEFORE\n" + home.report())
    print("\nThis review changed nothing. Own files are changed only by improve.py, after approval. taskoutfit keeps its data in " + str(home.HOME))


def split(value):
    return [x.strip() for x in (value or "").split(",") if x.strip()]


def apply(o, quiet=False):
    on, off = ([home.part_named(x) or x for x in split(v)] for v in (o.on, o.off))
    wrong = [p for p in on + off if p not in home.PARTS]
    if wrong:
        sys.exit(f"Unknown part: {', '.join(wrong)}. Parts: {', '.join(home.PARTS)}")
    a = home.answers()
    skills = home.find_skills()
    parts = dict(a["parts"]) if isinstance(a.get("parts"), dict) else {}
    if not a.get("done"):
        parts.update({p: False for p in twins(skills)})
    parts.update({p: True for p in on})
    parts.update({p: False for p in off})
    a.update(done=int(time.time()), asked=a.get("asked") or int(time.time()), parts=parts)
    a.update({k: v for k, v in (("language", o.language), ("pace", o.pace), ("work", split(o.work)), ("projects", o.projects)) if v})
    home.save(a)
    if not home.PROFILE.exists():
        home.write(home.PROFILE, PROFILE)
    if home.has("skills"):
        home.list_skills()
    if home.has("backup") and not home.backups() and home.CONFIG.is_dir():
        home.backup()
    show(connect.refresh())
    if not quiet:
        check()


def show(notes):
    for n in notes:
        print("! " + n)


def check():
    print(home.report())
    print(connect.report())
    bad = [f for f in ("prompts/rules.md", "hooks/hooks.json", "skills/setup/SKILL.md", "fields/fields.json", "fields/professions.json", "fields/methods/accountant.md", "tools/catalogue.json", "tools/packs.json") if not (home.ROOT / f).is_file()]
    if len(home.session_rules()) < 200 and home.has("rules"):
        bad.append("the rules for a new chat")
    print("✓ all files are in place" if not bad else "✗ missing: " + ", ".join(bad) + ". Reinstall the plugin.")
    if (home.HOME == home.ALONE or not shutil.which("claude")) and connect.known()["programs"]:
        return  # used without Claude Code
    if not intake.claude_version():
        print("✗ the claude command was not found: levels and briefs will not work. Set TASKOUTFIT_CLAUDE to its full path.")
    elif not intake.signed_in():
        print("✗ one step for the person: run `claude auth login` in a terminal. The command has its own sign-in, separate from the app.")
    else:
        print("✓ the claude command is found and signed in")


def export(folder):
    """Copy the portable skills for another agent. A folder that is already there is never touched."""
    root, skills = Path(folder).expanduser(), connect.portable()
    taken = [n for n in skills if (root / n).exists()]
    if taken:
        sys.exit(f"Already in {root}: {', '.join(taken)}. Nothing was changed. Move them away first, or choose another folder.")
    for name, files in skills.items():
        for path, body in files.items():
            home.write(root / name / path, body)
    print(f"Copied to {root}: {', '.join(skills)}\nTo undo, delete these {len(skills)} folders. These are copies: export again after an update.")


def chat(folder):
    """For ChatGPT, Gemini, Claude and others in a browser: nothing can be installed there, but text can be pasted and skills uploaded."""
    root = Path(folder).expanduser() / "taskoutfit-for-chats"
    if root.exists():
        sys.exit(f"{root} already exists, nothing was changed")
    home.write(root / "rules-to-paste.txt", home.rule("Short") + "\n")
    for name, files in connect.portable().items():
        with zipfile.ZipFile(root / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for path, body in files.items():
                z.writestr(f"{name}/{path}", body)
    print(f"{root}\nrules-to-paste.txt: paste into the custom instructions of the chat.\n"
          "*.zip: skills, upload them where the service lets you add your own (claude.ai: Settings → Capabilities → Skills; Gemini: Customize → Skills).")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["start", "look", "apply", "check", "remember", "backup", "connect", "disconnect", "programs", "export", "rules", "chat", "team", "reset", "remove", "upkeep"])
    p.add_argument("value", nargs="?", default="")
    p.add_argument("--pace", choices=list(home.PACES))
    p.add_argument("--yes", action="store_true")
    for name in ("language", "work", "projects", "on", "off", "topic", "project", "pin"):
        p.add_argument("--" + name, default="")
    o = p.parse_args()
    try:
        run(o)
    except connect.Stop as e:
        sys.exit(f"{e}. No existing file was changed.")


def run(o):
    if o.what == "start":
        body = home.text(home.ROOT / "skills/setup/SKILL.md").split("---\n", 2)[2]
        print(body.replace("${CLAUDE_PLUGIN_ROOT}", str(home.ROOT)).strip() + "\n")
    if o.what in ("start", "look"):
        look()
    elif o.what == "apply":
        apply(o)
    elif o.what == "check":
        check()
    elif o.what == "remember":
        path = home.remember(o.value, o.topic)
        print(f"Saved: {path}" if path else "Nothing new to save")
        show(connect.refresh() if path else [])
    elif o.what == "connect":
        show(connect.project(o.project) if o.project else connect.connect(split(o.value)))
        print(connect.report() + "\nStart a new chat there for the rules to be read.")
    elif o.what == "disconnect":
        names = [f"project:{Path(o.project).expanduser().resolve()}"] if o.project else list(connect.known()["programs"]) if o.value == "all" else split(o.value)
        show(connect.disconnect(names))
        print(connect.report())
    elif o.what == "programs":
        print(connect.report())
    elif o.what == "backup":
        print(f"Copied: {home.backup()}\nIt holds your settings, keys in them included: do not share it.")
    elif o.what == "export":
        export(o.value or "~/.agents/skills")
    elif o.what == "rules":
        print(connect.rules_text())
    elif o.what == "chat":
        chat(o.value or ".")
    elif o.what == "team":
        import team
        print(team.make(Path(o.value or "taskoutfit-team").expanduser(), o.pace, split(o.off), o.pin or "commit"))
    elif o.what == "upkeep":
        home.upkeep()
    elif o.what == "reset":
        now = int(time.time())
        home.save({"asked": now})
        show(connect.refresh())
        print("The answers were reset to the defaults. Preferences, corrections and copies are retained in " + str(home.HOME))
    elif o.what == "remove":
        files = [f for f in home.HOME.rglob("*") if f.is_file()] if home.HOME.is_dir() else []
        others = connect.known()["programs"]
        changed = sorted({c["path"] for c in improve.log()})
        print("\n".join([f"our block and skills in: {n}" for n in others] + [f"goes back to the earlier version: {c}" for c in changed] + [str(f) for f in files]) or "Nothing is kept")
        if files and o.yes:
            show(connect.disconnect(list(others)))
            left, notes = improve.undo(yes=True)
            print("\n".join(notes))
            for f in home.HOME.iterdir():
                if left and f in (improve.DONE, improve.COPIES):
                    continue  # the only earlier versions of files the person edited since
                shutil.rmtree(f) if f.is_dir() and not f.is_symlink() else f.unlink()
            if left:
                print(f"Kept, because these files were edited after our change: {improve.COPIES}")
            else:
                home.HOME.rmdir()
            print("Permanently deleted. To remove the plugin itself: claude plugin uninstall taskoutfit@taskoutfit")
        elif files:
            print("Nothing has been deleted. To delete these files permanently, add --yes")


if __name__ == "__main__":
    main()
