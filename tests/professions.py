"""Checks the profession cards without calling a model: the choice on example messages, the shape of each card, the public list. Run: python3 tests/professions.py"""
import json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from fields import HERE, PROFESSIONS, check_part, method, methods, profession, public_list, ready

# Everyday messages that belong to no profession: a card here would only waste tokens.
NOTHING = """привет, как дела | спасибо, всё отлично | сделай короче | поменяй цвет кнопки на синий | сколько будет 15% от 340
найди файл с отчётом на рабочем столе | удали старые скриншоты | почини баг в скрипте на python | что ты умеешь | продолжай
сделай сайт для барбершопа чтоб дизайн был топ | собери таблицу расходов в excel | объясни, что такое кредит | как дела с проектом | запусти тесты
сделай слайды про фотосинтез | напиши код для калькулятора | который час в токио | сравни две версии файла | сделай то же самое для второй папки
hi, how are you | thanks, that works | make it shorter | change the button colour to blue | what is a mortgage
find the report on my desktop | delete old screenshots | fix this bug in my python script | run the tests | rename these files
continue | what can you do | sort this list by date | explain photosynthesis | make the text bigger
сделай резервную копию папки | какая погода завтра | напиши привет на трёх языках | сделай сайт для кафе с меню | удали дубликаты фото в папке | как установить python
переименуй файлы по дате | сравни эти два варианта и выбери лучший | что нового в мире | исправь ошибку на странице входа | кто написал войну и мир | сделай фон темнее
добавь кнопку выхода | напиши функцию, которая считает среднее | открой вчерашний документ | как дела у команды | do it again but faster | what time is it in Tokyo
add a dark mode | convert this video to mp4 | make a folder for my photos | who won the match yesterday | write a function that sorts a list | fix the typo in the header
undo the last change | why did the build take so long | create an html page with my name | how tall is Everest | move these files to the desktop | which file is bigger
check my changes | update the readme | summarize this file | remind me what we did"""

bad = []
seen = set()
rows = [l.split(" | ") for l in (ROOT / "tests/professions.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
for name, *messages in rows:
    seen.add(name)
    for m in messages:
        got = profession(m)
        if not got or got["name"] != name:
            bad.append(f"{m!r}: expected {name}, got {got['name'] if got else 'nothing'}")
quiet = [m.strip() for l in NOTHING.splitlines() for m in l.split(" | ")]
for m in quiet:
    got = profession(m)
    if got:
        bad.append(f"{m!r}: expected nothing, got {got['name']}")
names = {p["name"] for p in PROFESSIONS}
bad += [f"{n}: no example messages" for n in names - seen]
files = {f.stem for f in (HERE / "professions").glob("*.md")}
bad += [f"{n}: a card without a line in professions.json, or the reverse" for n in files ^ names]
for p in PROFESSIONS:
    if p["name"] not in files:
        continue
    t = (HERE / p["file"]).read_text(encoding="utf-8")
    text, _, sources = t.partition("## Sources")
    for problem, found in {
        "fewer than three checks": check_part(t).count("\n| ") < 3,
        "longer than 2500 characters": len(t) > 2500,
        "a reference without a source, or the reverse": set(re.findall(r"\[(\d+)\]", text)) != set(re.findall(r"(?m)^(\d+)\. ", sources)),
        "a personal path or address": bool(re.search(r"/Users/|/home/|@\w+\.\w+", t)),
    }.items():
        if found:
            bad.append(f"{p['file']}: {problem}")
# Methods: three for each profession, short, and the fitting one is chosen by the words of the request.
bad += [f"methods/{n}.md: a file without a profession, or the reverse" for n in {f.stem for f in (HERE / "methods").glob("*.md")} ^ names]
for p in PROFESSIONS:
    text = (HERE / f"methods/{p['name']}.md").read_text(encoding="utf-8")
    found = methods(p["name"])
    if len(found) != 3 or text.count("\n## ") != 3 or any(not stems or not 120 < len(steps) < 700 for _, stems, steps in found):
        bad.append(f"methods/{p['name']}.md: not three methods with words and a short text")
    if re.search(r"[а-яё]", re.sub(r"<!--.*?-->", "", text), re.I) or re.search(r"/Users/|/home/|@\w+\.\w+", text):
        bad.append(f"methods/{p['name']}.md: text outside English, or personal data")
    longest = max(len(ready(p["name"], stems[0])) for _, stems, _ in found) - 3 * len(str(HERE))
    if longest > 2600:
        bad.append(f"{p['name']}: a request would receive {longest} characters")
packs = json.loads((ROOT / "tools/packs.json").read_text(encoding="utf-8"))["packs"]
for k in packs:
    if not set(k["professions"]) <= names or not k["professions"] or not (k["tokens"] > 0 and k["skills"] > 0 and k["licence"] and k["seen"]) or not re.fullmatch(r"claude plugin marketplace add [\w.-]+/[\w.-]+ && claude plugin install [\w.-]+@[\w.-]+", k["install"]):
        bad.append(f"packs.json, {k['name']}: an unknown profession or an incomplete entry")
chosen = 0
for line in (ROOT / "tests/methods.txt").read_text(encoding="utf-8").splitlines():
    name, start, *messages = line.split(" | ")
    for m in messages:
        card, best = profession(m), method(name, m)
        chosen += 1
        if not card or card["name"] != name or not best or not best[0].startswith(start):
            bad.append(f"{m!r}: expected {name}, {start}; got {card and card['name']}, {best and best[0]}")
# Short words must not match inside other words.
import fields
hit = lambda word, text: bool(re.search(fields.stem(word), text))
assert hit("ad", "an ad campaign") and hit("ad", "two ads") and not hit("ad", "add my address") and not hit("cat", "the category") and not hit("то", "только это")
assert hit("plan", "planning a move") and hit("3d", "a 3d model") and hit("b/у", "куплю b/у стол") and method("plumber", "zzz") is None
got = ready("plumber", "the kitchen tap is leaking")
assert "METHOD, " in got and "Sources" not in got and "[1]" not in got and "Checks:" in got and "Other methods, open only" in got and "METHOD, " not in ready("plumber", "zzz")
if (ROOT / "docs/PROFESSIONS.md").read_text(encoding="utf-8") != public_list():
    bad.append("docs/PROFESSIONS.md is behind the cards: python3 scripts/fields.py --page")
print("\n".join("WRONG: " + b for b in bad))
print(f"professions: {len(PROFESSIONS)} cards, {2 * len(rows)} messages, {len(quiet)} everyday messages, {chosen} messages on methods, errors: {len(bad)}")
sys.exit(bool(bad))
