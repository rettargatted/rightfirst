#!/usr/bin/env python3
"""taskoutfit: setup for any of your AI programs. Run it without anything and answer the questions, Enter takes the suggestion.

python3 install.py                      questions, then one confirmation
python3 install.py --yes [options]      no questions: --programs claude,codex --work "…" --pace balanced --language "…" --off part,part
python3 install.py update               after `git pull`: refresh the rules and skills
python3 install.py remove               show everything that will be removed, then ask"""
import argparse, os, shutil, subprocess, sys
from pathlib import Path

if sys.version_info < (3, 9):
    sys.exit("taskoutfit needs Python 3.9 or newer, this is " + sys.version.split()[0])
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
import connect, home, setup

PLUGIN = ["claude", "plugin", "install", "taskoutfit", "--marketplace", "rettargatted/taskoutfit"]
RU = (home.data(home.CONFIG / "settings.json").get("language") or setup.language()).lower().startswith(("ru", "рус"))
T = {
    "programs": ("Which AI programs do you use? Found on this computer:", "Какими ИИ-программами вы пользуетесь? На этом компьютере нашлись:"),
    "none": ("No supported AI program was found. Install one of these first: Claude Code, GitHub Copilot CLI, Codex, Gemini CLI, OpenCode, Cursor.\nFor a chat on a website: python3 scripts/setup.py chat .",
             "Подходящих ИИ-программ не нашлось. Сначала поставьте одну из них: Claude Code, GitHub Copilot CLI, Codex, Gemini CLI, OpenCode, Cursor.\nДля чата на сайте: python3 scripts/setup.py chat ."),
    "numbers": ("Numbers with commas, Enter for all: ", "Номера через запятую, Enter: все: "),
    "work": ("What do you mostly do with AI?", "Для чего вам в основном нужен ИИ?"),
    "work_ask": ("Numbers or your own words, Enter to skip: ", "Номера или своими словами, Enter: пропустить: "),
    "pace": ("What matters more?", "Что важнее?"),
    "pace_ask": ("Number, Enter for 2: ", "Номер, Enter: 2: "),
    "parts": ("Which parts to switch on?", "Какие части включить?"),
    "parts_all": ("all, recommended: they stay quiet until they are needed", "все, рекомендуется: они не мешают, пока не нужны"),
    "parts_each": ("go through them one by one", "выбрать каждую отдельно"),
    "parts_ask": ("Number, Enter for 1: ", "Номер, Enter: 1: "),
    "yn": ("[Y/n] ", "[Д/н] "),
    "will": ("This will be done:", "Будет сделано:"),
    "claude": ("Claude Code: the plugin is installed with", "Claude Code: плагин ставится командой"),
    "block": ("one marked block is added at the end, your text stays", "в конец добавится один помеченный блок, ваш текст останется"),
    "skills": ("our skills in", "наши навыки в"),
    "go": ("Go ahead? [Y/n] ", "Делаем? [Д/н] "),
    "stopped": ("Nothing was changed.", "Ничего не изменено."),
    "done": ("Ready. Start a new chat in your program and write as usual. To change anything say \"taskoutfit setup\" there.",
             "Готово. Начните новый чат в своей программе и пишите как обычно. Что-то изменить: скажите там «настрой taskoutfit»."),
    "remove": ("Remove all of this for good? [y/N] ", "Удалить всё это насовсем? [д/Н] "),
}
WORK = [("websites and design", "сайты и дизайн"), ("code and apps", "код и приложения"), ("texts and documents", "тексты и документы"),
        ("data and research", "данные и исследования"), ("business and marketing", "бизнес и маркетинг"), ("study", "учёба")]
PACE = [("economical", "spend less", "тратить меньше"), ("balanced", "a balance (recommended)", "баланс (рекомендуется)"), ("careful", "quality, more checks", "качество, больше проверок")]
PART = {"pipeline": "сам решает, сколько проверок нужно задаче", "brief": "превращает короткую просьбу в полное описание", "fields": "профессиональные правила для 13 областей",
        "rules": "общие правила работы: проверять, а не угадывать", "memory": "помнит ваши исправления", "skills": "знает ваши собственные навыки", "tools": "советует проверенный инструмент, когда его не хватает",
        "plan": "ведёт большую работу через несколько чатов", "prompt": "пишет промпты для других ИИ", "full_check": "строгая проверка для здоровья, денег, права и удаления", "backup": "раз в неделю копирует настройки Claude"}


def t(key):
    return T[key][RU]


def ask(text):
    try:
        return input(text).strip()
    except EOFError:
        return ""


def yes(text, default=True):
    a = ask(text).lower()
    return default if not a else a[0] in "yд"


def pick(answer, options):
    """Numbers from the answer; what is not a number is kept as words."""
    out = []
    for x in [x.strip() for x in answer.split(",") if x.strip()]:
        out.append(options[int(x) - 1] if x.isdigit() and 0 < int(x) <= len(options) else x)
    return out


def found():
    return (["claude"] if shutil.which("claude") else []) + connect.found()


def title(name):
    return "Claude Code" if name == "claude" else connect.PROGRAMS[name]["title"]


def questions(o):
    here = found()
    if not here:
        sys.exit(t("none"))
    print(t("programs"))
    for i, n in enumerate(here, 1):
        print(f"  {i}. {title(n)}")
    chosen = [n for n in pick(ask(t("numbers")), here) if n in here] or here
    print("\n" + t("work"))
    for i, w in enumerate(WORK, 1):
        print(f"  {i}. {w[RU]}")
    work = pick(ask(t("work_ask")), [w[0] for w in WORK])
    print("\n" + t("pace"))
    for i, p in enumerate(PACE, 1):
        print(f"  {i}. {p[1 + RU]}")
    pace = (pick(ask(t("pace_ask")), [p[0] for p in PACE]) or ["balanced"])[0]
    print(f"\n{t('parts')}\n  1. {t('parts_all')}\n  2. {t('parts_each')}")
    off = []
    if ask(t("parts_ask")) == "2":
        off = [p for p in (home.PARTS if "claude" in chosen else connect.PARTS) if not yes(f"  {home.NAMES[p][0]}: {PART[p] if RU else home.PARTS[p]} {t('yn')}")]
    o.programs, o.work, o.pace, o.off = ",".join(chosen), ", ".join(work), pace if pace in home.PACES else "balanced", ",".join(off)
    if RU and not o.language:
        o.language = "Russian"


def plan(names):
    print("\n" + t("will"))
    for n in names:
        if n == "claude":
            print(f"  • {t('claude')} `{' '.join(PLUGIN)}`")
        elif connect.PROGRAMS[n]["rules"]:
            print(f"  • {title(n)}: {connect.PROGRAMS[n]['rules']}, {t('block')}")
    if [n for n in names if n != "claude"]:
        print(f"  • {t('skills')} {connect.SKILLS}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", nargs="?", choices=["install", "update", "remove"], default="install")
    p.add_argument("--yes", action="store_true")
    p.add_argument("--pace", choices=list(home.PACES))
    for name in ("programs", "work", "language", "on", "off", "projects"):
        p.add_argument("--" + name, default="")
    o = p.parse_args()
    if o.what == "update":
        setup.show(connect.refresh())
        return setup.check()
    if o.what == "remove":
        run = lambda *a: subprocess.run([sys.executable, str(home.ROOT / "scripts/setup.py"), "remove", *a])
        run()
        if o.yes or sys.stdin.isatty() and yes(t("remove"), False):
            run("--yes")
        return
    if not o.yes:
        if not sys.stdin.isatty():
            setup.look()
            sys.exit("\nNo terminal to ask in. Ask the person what they use, what they do and what matters more, then run: python3 install.py --yes --programs … --work … --pace …")
        questions(o)
    names = setup.split(o.programs) or found()
    wrong = [n for n in names if n != "claude" and n not in connect.PROGRAMS]
    if wrong or not names:
        sys.exit(f"Unknown program: {', '.join(wrong)}. Known: claude, {', '.join(connect.PROGRAMS)}" if wrong else t("none"))
    plan(names)
    if not o.yes and not yes(t("go")):
        sys.exit(t("stopped"))
    others = [n for n in names if n != "claude"]
    try:
        setup.apply(o, quiet=True)
        if others:
            setup.show(connect.connect(others))
    except connect.Stop as e:
        sys.exit(str(e))
    if "claude" in names and not os.environ.get("TASKOUTFIT_TEST"):
        subprocess.run(PLUGIN)
    print()
    setup.check()
    print("\n" + t("done"))


if __name__ == "__main__":
    main()
