"""Other AI programs, parts on and off in plain words, team files, the installer. No model, no network, only a temporary home folder. Run: python3 tests/connect.py"""
import json, os, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = Path(tempfile.mkdtemp()).resolve()
for k in [k for k in os.environ if k.startswith("CLAUDE_PLUGIN_OPTION_") or k in ("COPILOT_HOME", "CODEX_HOME", "CLAUDE_CONFIG_DIR")]:
    del os.environ[k]
os.environ.update(HOME=str(T), TASKOUTFIT_STATE=str(T / "state"), TASKOUTFIT_TEST="1", TASKOUTFIT_CLAUDE="/nonexistent")
SETUP, HOOK = ROOT / "scripts/setup.py", ROOT / "scripts/taskoutfit.py"


def run(*a, code=0, script=SETUP, **more):
    p = subprocess.run([sys.executable, str(script), *a], capture_output=True, text=True, **more)
    assert p.returncode == code, (a, p.stdout, p.stderr)
    return p.stdout + p.stderr


def hook(prompt):
    p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps(dict(hook_event_name="UserPromptSubmit", session_id="s", prompt=prompt)), capture_output=True, text=True)
    assert p.returncode == 0 and not p.stderr, p
    return json.loads(p.stdout or "{}")


def put(path, body):
    (T / path).parent.mkdir(parents=True, exist_ok=True)
    (T / path).write_bytes(body)


def tree(skip=(".claude/taskoutfit", ".taskoutfit", "state")):
    return {r: p.read_bytes() for p in T.rglob("*") if p.is_file() and not (r := p.relative_to(T).as_posix()).startswith(skip)}


copilot, codex, gemini, skills = T / ".copilot/copilot-instructions.md", T / ".codex/AGENTS.md", T / ".gemini/GEMINI.md", T / ".agents/skills"
put(".claude/settings.json", b"{}")
put(".copilot/copilot-instructions.md", "Мои правила\r\nбез новой строки в конце".encode())
put(".codex/AGENTS.md", b"Mine\n")
put(".gemini/settings.json", b"{}")
put(".agents/skills/full-check/SKILL.md", b"my own skill")
os.chmod(codex, 0o600)
before = tree()

# on: the person's text first and unchanged, one block, no placeholders
out = run("connect", "copilot,codex,gemini")
assert "your own skill with the same name" in out and (skills / "full-check/SKILL.md").read_bytes() == b"my own skill"
for f, own in ((copilot, before[".copilot/copilot-instructions.md"]), (codex, b"Mine\n"), (gemini, b"")):
    b = f.read_bytes()
    assert b.startswith(own) and b.count(b"taskoutfit:start") == 1 and b"smallest complete change" in b and b"{script}" not in b and b"{app}" not in b, f
assert codex.stat().st_mode & 0o777 == 0o600 and len(codex.read_bytes()) < 12_000
assert (skills / "write-ai-prompt/SKILL.md").is_file() and "{app}" not in (skills / "taskoutfit/SKILL.md").read_text()
once = tree(); run("connect", "copilot,codex,gemini"); assert tree() == once, "a second time changes nothing"

# a correction reaches every program; a switched-off part leaves, comes back
run("remember", "prices in euros"); assert all(b"prices in euros" in f.read_bytes() for f in (copilot, codex, gemini))
run("apply", "--off", "prompt writer,memory"); assert not (skills / "write-ai-prompt").exists() and b"prices in euros" not in codex.read_bytes()
run("apply", "--on", "prompt,memory"); assert (skills / "write-ai-prompt").is_dir() and b"prices in euros" in codex.read_bytes()

# plain words
for text, part, on in (("taskoutfit off memory", "memory", False), ("Turn on memory in taskoutfit", "memory", True), ("выключи в taskoutfit память", "memory", False), ("taskoutfit включи память", "memory", True),
                       ("switch off checks in taskoutfit please", "pipeline", False), ("taskoutfit on checks", "pipeline", True), ("taskoutfit off strict check", "full_check", False), ("верни в taskoutfit строгую проверку", "full_check", True)):
    assert hook(text)["decision"] == "block" and json.loads((T / ".claude/taskoutfit/setup.json").read_text())["parts"][part] is on, text
assert "in this chat" in hook("taskoutfit off")["reason"] and "in this chat" in hook("taskoutfit on")["reason"]
os.environ["CLAUDE_PLUGIN_OPTION_PARTS_OFF"] = "tools, backup"
assert "organization" in hook("taskoutfit on tools")["reason"] and "switched off by your organization" in hook("taskoutfit status")["reason"]
del os.environ["CLAUDE_PLUGIN_OPTION_PARTS_OFF"]

# what the person changed in our files is theirs
(skills / "plan-big-job/SKILL.md").write_text("edited"); assert "changed by you" in run("connect", "codex") and (skills / "plan-big-job/SKILL.md").read_text() == "edited"
codex.write_bytes(codex.read_bytes() + b"Added later\n")
assert "changed by you" in run("disconnect", "all")
(skills / "plan-big-job/SKILL.md").unlink(); (skills / "plan-big-job").rmdir()
assert codex.read_bytes() == b"Mine\nAdded later\n"; codex.write_bytes(b"Mine\n")
assert tree() == before, "off gives everything back"

# special cases: damaged block, another encoding, override file, OpenCode with CLAUDE.md, Cursor, a link
put(".codex/AGENTS.md", b"Mine\n<!-- taskoutfit:start -->\nhalf")
was = tree(); assert "damaged" in run("connect", "copilot,codex", code=1) and tree() == was, "nothing is changed halfway"
put(".codex/AGENTS.md", "Правила".encode("cp1251")); assert "UTF-8" in run("connect", "codex", code=1)
put(".codex/AGENTS.md", b"Mine\n"); put(".codex/AGENTS.override.md", b"Wins\n"); put(".claude/CLAUDE.md", b"Rules\n")
(T / ".codex/AGENTS.override.md").replace(T / "dot.md"); (T / ".codex/AGENTS.override.md").symlink_to(T / "dot.md")
was = tree(); out = run("connect", "codex,opencode,cursor")
assert codex.read_bytes() == b"Mine\n" and b"taskoutfit:start" in (T / "dot.md").read_bytes() and (T / ".codex/AGENTS.override.md").is_symlink()
assert "only the skills were added" in out and not (T / ".config/opencode/AGENTS.md").exists() and "Cursor keeps" in out
run("disconnect", "all"); assert tree() == was
assert "Unknown program" in run("connect", "nonsense", code=1)

# a project for a team: nothing personal inside
run("apply", "--work", "secret hobby", "--language", "Spanish")
(T / "repo").mkdir(); run("connect", "--project", str(T / "repo"))
shared = b"".join(p.read_bytes() for p in (T / "repo").rglob("*") if p.is_file())
assert b"smallest complete change" in shared and not any(x in shared for x in (b"euros", b"secret hobby", b"Spanish", str(T).encode(), str(ROOT).encode()))
run("disconnect", "--project", str(T / "repo")); assert not list((T / "repo").iterdir())

# files for a company
run("team", str(T / "team"), "--pin", "a" * 40, "--pace", "economical", "--off", "tools,backup")
m, r = (json.loads((T / "team" / f).read_text()) for f in ("company/50-taskoutfit.json", "repository/.claude/settings.json"))
assert m["extraKnownMarketplaces"]["taskoutfit"] == {"source": {"source": "github", "repo": "rettargatted/taskoutfit", "ref": "a" * 40}, "autoUpdate": False}
options = m["pluginConfigs"]["taskoutfit@taskoutfit"]["options"]
known = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["userConfig"]
assert options == {"max_level": 2, "full_per_day": 0, "parts_off": "tools, backup"} and set(options) <= set(known) and "pluginConfigs" not in r
assert "not empty" in run("team", str(T / "team"), "--pin", "version", code=1)

# everything away
run("connect", "copilot"); run("remove"); assert b"taskoutfit" in copilot.read_bytes()
run("remove", "--yes"); assert not (T / ".claude/taskoutfit").exists() and copilot.read_bytes() == before[".copilot/copilot-instructions.md"]

# the installer on a computer without Claude Code
os.environ["HOME"] = str(T / "new"); (T / "new/.codex").mkdir(parents=True)
assert "No terminal" in run(script=ROOT / "install.py", code=1, stdin=subprocess.DEVNULL) and not (T / "new/.codex/AGENTS.md").exists()
out = run("--yes", "--programs", "codex", "--pace", "careful", "--off", "memory", script=ROOT / "install.py")
assert "taskoutfit:start" in (T / "new/.codex/AGENTS.md").read_text() and (T / "new/.taskoutfit/data/setup.json").is_file() and not (T / "new/.claude").exists() and "claude command" not in out
run("update", script=ROOT / "install.py")
run("remove", "--yes", script=ROOT / "install.py"); assert not [p for p in (T / "new").rglob("*") if p.is_file()]
# Every part named in the README tables can be switched by that name, in both languages.
import re as _re
for page, off, on in (("README.md", "taskoutfit off {}", "taskoutfit on {}"), ("README.ru.md", "выключи в taskoutfit {}", "включи в taskoutfit {}")):
    named = _re.findall(r"^\| \*\*([^*]+)\*\* \| ", (ROOT / page).read_text(encoding="utf-8"), _re.M)
    named = [n for n in named if n not in ("checked", "проверено")]
    code = "import sys; sys.path.insert(0, sys.argv[1]); import taskoutfit as t; print([t.part_switch(x) for x in sys.argv[2:]])"
    said = subprocess.run([sys.executable, "-c", code, str(ROOT / "scripts"), *[f.format(n) for n in named for f in (off, on)]], capture_output=True, text=True)
    got = eval(said.stdout or "[]")
    assert len(named) == 12 and len({g[0] for g in got if g}) == 12 and [g and g[1] for g in got] == [False, True] * 12, (page, named, got, said.stderr[-300:])

print("connect: all correct")
