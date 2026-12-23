"""The page of the project in other languages: up to date, complete, with links that lead somewhere and the same figures as in English. No model calls."""
import re, sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build

bad = []


def check(name, ok, got=""):
    if not ok:
        bad.append(name)
        print("WRONG", name, str(got)[:300])


figures = lambda text: sorted(set(re.findall(r"\d+(?:\.\d+)?", text)))
english = build.strings("en")
layout = (ROOT / "packaging/i18n/page.md").read_text(encoding="utf-8")
used = set(re.findall(r"\{(\w+)\}", layout)) - {"languages"}
check("the layout and the English strings match", used == set(english), used ^ set(english))
check("the files of strings are the languages of the row", {f.stem for f in (ROOT / "packaging/i18n").glob("*.txt")} == set(build.LANGUAGES) - {"ru"})
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for key in ("cost_text", "prof_text"):
    check(f"en: the figures of {key} are those of README.md", all(re.search(rf"\b{re.escape(n)}\b", readme) for n in figures(english[key])), figures(english[key]))
SAME = {"d1a", "install", "experimental", "message", "part", "program", "status", "request", "function", "how_levels"}  # words that may be the same in two languages
pages = build.pages()
for code in build.LANGUAGES:
    name = {"en": "README.md", "ru": "README.ru.md"}.get(code, f"docs/i18n/{code}.md")
    body = pages[name]
    check(f"{code}: the page is up to date", (ROOT / name).is_file() and (ROOT / name).read_text(encoding="utf-8") == body)
    row = build.ROW.findall(body)
    check(f"{code}: one row of languages, this one marked", len(row) == 1 and f"<b>{build.LANGUAGES[code]}</b>" in row[0] and row[0].count("<a ") == len(build.LANGUAGES) - 1, row)
    for link in re.findall(r'(?:href|src)="([^"#]+)|\]\(([^)#]+)', body):
        link = (link[0] or link[1]).split("#")[0]
        if link and not link.startswith("http"):
            check(f"{code}: {link} exists", ((ROOT / name).parent / link).exists())
    if code in ("en", "ru"):
        continue
    words = build.strings(code)
    check(f"{code}: every string is there", set(words) == set(english) and all(v.strip() for v in words.values()), set(words) ^ set(english))
    check(f"{code}: nothing is left in English", not [k for k in words if words[k] == english[k] and k not in SAME], [k for k in words if words[k] == english[k] and k not in SAME])
    for key in ("cost_text", "prof_text", "c_level", "requirement"):
        check(f"{code}: the figures of {key}", figures(words[key]) == figures(english[key]), (figures(words[key]), figures(english[key])))
    check(f"{code}: no cell breaks a table", not [k for k, v in words.items() if "|" in v])
print(f"languages: {len(bad)} wrong" if bad else "languages: all correct")
sys.exit(1 if bad else 0)
