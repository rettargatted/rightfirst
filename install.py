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
    "programs": ("AI programs found on this computer:", "ИИ-программы, найденные на этом компьютере:"),
    "none": ("No supported AI program was found. Install one of these first: Claude Code, GitHub Copilot CLI, Codex, Gemini CLI, OpenCode, Cursor.\nFor a chat on a website: python3 scripts/setup.py chat .",
             "Поддерживаемые ИИ-программы не найдены. Сначала установите одну из них: Claude Code, GitHub Copilot CLI, Codex, Gemini CLI, OpenCode, Cursor.\nДля чата на сайте: python3 scripts/setup.py chat ."),
    "numbers": ("Select by number, separated by commas (Enter: all): ", "Укажите номера через запятую (Enter: все): "),
    "work": ("Main areas of work with AI:", "Основные направления работы с ИИ:"),
    "work_ask": ("Numbers or a description (Enter: skip): ", "Номера или описание (Enter: пропустить): "),
    "pace": ("Priority:", "Приоритет:"),
    "pace_ask": ("Number (Enter: 2): ", "Номер (Enter: 2): "),
    "parts": ("Components:", "Компоненты:"),
    "parts_all": ("all (recommended); each is used only when a task requires it", "все (рекомендуется); каждый используется, только когда этого требует задача"),
    "parts_each": ("select individually", "выбрать по отдельности"),
    "parts_ask": ("Number (Enter: 1): ", "Номер (Enter: 1): "),
    "yn": ("[Y/n] ", "[Д/н] "),
    "will": ("Planned changes:", "Планируемые изменения:"),
    "claude": ("Claude Code: the plugin will be installed with", "Claude Code: плагин будет установлен командой"),
    "block": ("one marked section will be added at the end; the existing text is preserved", "в конец будет добавлен один помеченный раздел, существующий текст сохраняется"),
    "skills": ("skills of taskoutfit:", "навыки taskoutfit:"),
    "go": ("Apply these changes? [Y/n] ", "Применить изменения? [Д/н] "),
    "stopped": ("No changes were made.", "Изменения не внесены."),
    "done": ("Installation is complete. The settings take effect in a new chat. To change them, send \"taskoutfit setup\" there.",
             "Установка завершена. Настройки действуют в новом чате. Чтобы изменить их, отправьте там «настрой taskoutfit»."),
    "remove": ("Permanently delete all of the above? [y/N] ", "Безвозвратно удалить всё перечисленное? [д/Н] "),
}
WORK = [("websites and design", "сайты и дизайн"), ("code and apps", "код и приложения"), ("texts and documents", "тексты и документы"),
        ("data and research", "данные и исследования"), ("business and marketing", "бизнес и маркетинг"), ("study", "учёба")]
PACE = [("economical", "lower usage", "меньший расход"), ("balanced", "a balance (recommended)", "баланс (рекомендуется)"), ("careful", "quality, with more checks", "качество, с большим числом проверок")]
PART = {"model": "поручает запросы, которым не нужна модель чата, менее дорогой модели", "pipeline": "определяет глубину проверки для каждого запроса", "brief": "преобразует краткий запрос в техническое задание", "fields": "правила соответствующей профессии: 13 подробных стандартов, 142 профессии и задачи",
        "rules": "общие правила: проверка вместо предположений", "memory": "сохраняет ваши исправления и применяет их в дальнейшей работе", "skills": "учитывает установленные навыки", "tools": "рекомендует проверенный инструмент, если он необходим",
        "plan": "ведёт крупные проекты на протяжении нескольких чатов", "prompt": "готовит промпты для других ИИ-инструментов", "full_check": "расширенная проверка: здоровье, деньги, право, безвозвратное удаление", "backup": "еженедельная локальная копия настроек Claude"}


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
