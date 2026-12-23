"""Checks the profession cards without calling a model: the choice on example messages, the shape of each card, the public list. Run: python3 tests/professions.py"""
import re, sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from fields import HERE, PROFESSIONS, check_part, profession, public_list

# Everyday messages that belong to no profession: a card here would only waste tokens.
NOTHING = """привет, как дела | спасибо, всё отлично | сделай короче | поменяй цвет кнопки на синий | сколько будет 15% от 340
найди файл с отчётом на рабочем столе | удали старые скриншоты | почини баг в скрипте на python | что ты умеешь | продолжай
сделай сайт для барбершопа чтоб дизайн был топ | собери таблицу расходов в excel | объясни, что такое кредит | как дела с проектом | запусти тесты
сделай слайды про фотосинтез | напиши код для калькулятора | который час в токио | сравни две версии файла | сделай то же самое для второй папки
hi, how are you | thanks, that works | make it shorter | change the button colour to blue | what is a mortgage
find the report on my desktop | delete old screenshots | fix this bug in my python script | run the tests | rename these files
continue | what can you do | sort this list by date | explain photosynthesis | make the text bigger"""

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
if (ROOT / "docs/PROFESSIONS.md").read_text(encoding="utf-8") != public_list():
    bad.append("docs/PROFESSIONS.md is behind the cards: python3 scripts/fields.py --page")
print("\n".join("WRONG: " + b for b in bad))
print(f"professions: {len(PROFESSIONS)} cards, {2 * len(rows)} messages, {len(quiet)} everyday messages, errors: {len(bad)}")
sys.exit(bool(bad))
