#!/usr/bin/env python3
"""First setup and upkeep of taskoutfit. No model calls and no network.

setup.py start                     what to do, for Claude, together with `look`
setup.py look                      what is already on this computer
setup.py apply [options]           save the answers, switch the parts, check them
    --language "Spanish"  --pace economical|balanced|careful  --work "websites, letters"
    --projects <folder>   --on part,part   --off part,part
setup.py check                     what is on
setup.py remember "<rule>" [--topic design]   keep a correction
setup.py backup                    copy the Claude settings now
setup.py export <folder>           copy the skills for other agents, usually to ~/.agents/skills
setup.py rules                     print the working rules, to paste into the rules file of another agent
setup.py gemini <folder>           pack the prompt skill for upload to the Gemini app
setup.py reset                     forget the answers, back to defaults
setup.py remove [--yes]            show, and with --yes delete, everything taskoutfit keeps about you"""
import argparse, locale, os, re, shutil, subprocess, sys, time, zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import home, intake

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
          f"Own rules (CLAUDE.md): {f'{len(rules)} characters, they stay as they are and win over ours' if rules else 'none'}\n"
          f"Own hooks: {', '.join(hooks) if isinstance(hooks, dict) and hooks else 'none'}\n"
          f"Own skills: {len(skills)}{': ' + ', '.join(list(skills)[:30]) if skills else ''}\n"
          f"Python: {sys.version.split()[0]}\nclaude command: {version or 'NOT FOUND'}"
          + ("" if not version else ", signed in" if intake.signed_in() else ", NOT SIGNED IN: levels and briefs will not work until the person runs `claude auth login` in a terminal once"))
    for part, names in twins(skills).items():
        print(f"Does the same as our part `{part}`: {', '.join(names)}. It stays, ours will be switched off unless the person wants it.")
    if isinstance(hooks, dict) and "UserPromptSubmit" in hooks:
        print("Another program also reads every message. If it rewrites requests too, suggest --off brief.")
    if home.answers().get("done"):
        print("\nSETUP WAS DONE BEFORE\n" + home.report())
    print("\nNothing of the above will be changed. taskoutfit keeps its own files in " + str(home.HOME))


def split(value):
    return [x.strip() for x in (value or "").split(",") if x.strip()]


def apply(o):
    on, off = split(o.on), split(o.off)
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
    if home.has("backup") and not home.backups():
        home.backup()
    check()


def check():
    print(home.report())
    bad = [f for f in ("prompts/rules.md", "hooks/hooks.json", "skills/setup/SKILL.md", "fields/fields.json", "tools/catalogue.json") if not (home.ROOT / f).is_file()]
    if len(home.session_rules()) < 200 and home.has("rules"):
        bad.append("the rules for a new chat")
    print("✓ all files are in place" if not bad else "✗ missing: " + ", ".join(bad) + ". Reinstall the plugin.")
    if not intake.claude_version():
        print("✗ the claude command was not found: levels and briefs will not work. Set TASKOUTFIT_CLAUDE to its full path.")
    elif not intake.signed_in():
        print("✗ one step for the person: run `claude auth login` in a terminal. The command has its own sign-in, separate from the app.")
    else:
        print("✓ the claude command is found and signed in")


def portable():
    """The skills that work without Claude Code: {skill name: {file: text}}. The names say what each is for, because some tools show only names."""
    out = {}
    for name, new in (("prompt", "write-ai-prompt"), ("plan", "plan-big-job"), ("full-check", "full-check")):
        src = home.ROOT / "skills" / name
        out[new] = {f.relative_to(src).as_posix(): f.read_text(encoding="utf-8") for f in sorted(src.rglob("*.md"))}
        out[new]["SKILL.md"] = out[new]["SKILL.md"].replace(f"name: {name}\n", f"name: {new}\n", 1)
    import fields
    rows = "\n".join(f"| {f['about']} | [{f['file']}](references/{f['file']}) |" for f in fields.FIELDS)
    out["professional-rules"] = {"SKILL.md": f"""---
name: professional-rules
description: Professional requirements and checks with numbers for making a website, app, program, bot, document, presentation, table, research, data work or business text. Use before starting such work and again before handing it over.
---
# Professional rules

Open the one file that fits the task, two at most. Read its rules before you start, and go through its table of checks on the finished result. The person's own words win over these rules. Nothing fits: [new-field.md](references/new-field.md) says how to find the rules yourself.

| Task | Rules |
|---|---|
{rows}
""", "references/new-field.md": (fields.HERE / "new-field.md").read_text(encoding="utf-8").partition("## Keeping the set")[0]
        .replace('`python3 scripts/fields.py "<request>"` returns nothing', "no row of the table fits"),
        "references/measure.mjs": (fields.HERE / "measure.mjs").read_text(encoding="utf-8"),
        **{f"references/{f['file']}": (fields.HERE / f["file"]).read_text(encoding="utf-8") for f in fields.FIELDS}}
    return out


def export(folder):
    """Copy the portable skills for another agent. A folder that is already there is never touched."""
    root, skills = Path(folder).expanduser(), portable()
    taken = [n for n in skills if (root / n).exists()]
    if taken:
        sys.exit(f"Already in {root}: {', '.join(taken)}. Nothing was changed. Move them away first, or choose another folder.")
    for name, files in skills.items():
        for path, body in files.items():
            home.write(root / name / path, body)
    print(f"Copied to {root}: {', '.join(skills)}\nTo undo, delete these {len(skills)} folders. These are copies: export again after an update.")


def gemini(folder):
    path = Path(folder).expanduser() / "write-ai-prompt.zip"
    if path.exists():
        sys.exit(f"{path} already exists, nothing was changed")
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, body in portable()["write-ai-prompt"].items():
            z.writestr("write-ai-prompt/" + name, body)
    print(f"{path}\nIn Gemini: Customize → Skills → Create → Upload, choose this file.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["start", "look", "apply", "check", "remember", "backup", "export", "rules", "gemini", "reset", "remove", "upkeep"])
    p.add_argument("value", nargs="?", default="")
    p.add_argument("--pace", choices=list(home.PACES))
    p.add_argument("--yes", action="store_true")
    for name in ("language", "work", "projects", "on", "off", "topic"):
        p.add_argument("--" + name, default="")
    o = p.parse_args()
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
    elif o.what == "backup":
        print(f"Copied: {home.backup()}\nIt holds your settings, keys in them included: do not share it.")
    elif o.what == "export":
        export(o.value or "~/.agents/skills")
    elif o.what == "rules":
        print("# How to work\n\n" + home.rule("Always").partition("\n")[2])
    elif o.what == "gemini":
        gemini(o.value or ".")
    elif o.what == "upkeep":
        home.upkeep()
    elif o.what == "reset":
        now = int(time.time())
        home.save({"asked": now})
        print("The answers are forgotten, defaults are on. Your preferences, corrections and copies stay in " + str(home.HOME))
    elif o.what == "remove":
        files = [f for f in home.HOME.rglob("*") if f.is_file()] if home.HOME.is_dir() else []
        print("\n".join(str(f) for f in files) or "Nothing is kept")
        if files and o.yes:
            shutil.rmtree(home.HOME)
            print("Deleted for good. The plugin itself: claude plugin uninstall taskoutfit@taskoutfit")
        elif files:
            print("Nothing was deleted yet. To delete these files for good add --yes")


if __name__ == "__main__":
    main()
