"""The page of the project in other languages: up to date, complete, with links that lead somewhere and the same figures as in English. No model calls."""
import re, sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build, home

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
installing = (ROOT / "docs/PLUGINS.md").read_text(encoding="utf-8").split("## Installation")[1].split("## Use")[0]
commands = [line for block in re.findall(r"```bash\n(.*?)```", installing, re.S) for line in block.splitlines()] + [f"<b>{p}</b>" for p in ("Claude Code", *re.findall(r"^### (.+)", installing, re.M))]
LINK = "https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md"
for name, body in pages.items():
    blocks = re.findall(r"```text\n(.*?)\n```", body, re.S)
    check(f"{name}: one message for the AI, before every other command", len(blocks) == 1 and blocks[0].count("\n") == 5 and LINK in blocks[0] and f"{build.REPO}\n" in blocks[0] and body.index(blocks[0]) < body.index("claude plugin install"), blocks)
    folded = body.split(blocks[0])[1].split("\n## ")[1] if blocks else ""
    check(f"{name}: the other ways are folded sections below it", folded.count("<details>") == folded.count("</details>") >= 12 and "<details open" not in body, folded.count("<details>"))
    check(f"{name}: every program has its section and commands", not [c for c in commands if c not in folded], [c for c in commands if c not in folded])
guide = (ROOT / "INSTALL.md").read_text(encoding="utf-8")
check("INSTALL.md: the rules are the current ones", home.rule("Short").strip() in guide)
missing = [c for c in commands if c not in guide and not c.startswith("<b>")]
check("INSTALL.md: the commands of docs/PLUGINS.md", not missing, missing)
check("INSTALL.md: every program of docs/PLUGINS.md", set(re.findall(r"^### (.+)", installing, re.M)) <= set(re.findall(r"^### (.+)", guide, re.M)))
check("INSTALL.md: no flag that skips a question", not re.search(r"--consent|--dangerously|--yes\b|sudo (?!`)", guide.replace("`sudo`", "")))
print(f"languages: {len(bad)} wrong" if bad else "languages: all correct")
sys.exit(1 if bad else 0)
