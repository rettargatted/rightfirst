"""Moving from other plugins and back, going on with the last chat, the count of what was used, the guard as Claude Code calls it. No model calls, nothing outside a temporary folder."""
import json, os, subprocess, sys, tempfile, time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
TMP = Path(tempfile.mkdtemp())
CONFIG, WORK = TMP / "config", TMP / "work"
(CONFIG / "plugins").mkdir(parents=True)
(WORK / "src").mkdir(parents=True)
os.environ.update(HOME=str(TMP), CLAUDE_CONFIG_DIR=str(CONFIG), TASKOUTFIT_STATE=str(TMP / "state"), TASKOUTFIT_TEST="1", TASKOUTFIT_CLAUDE="/nonexistent")
sys.path.insert(0, str(ROOT / "scripts"))
import home, resume, switching, usage

home.save({"asked": 1})


def hook(script, **d):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / script)], input=json.dumps({"session_id": "c1", "cwd": str(WORK), **d}), capture_output=True, text=True, timeout=30, env=dict(os.environ))
    assert r.returncode == 0 and not r.stderr, r.stderr
    return json.loads(r.stdout or "{}")


def prompt(text, sid="c1"):
    return hook("taskoutfit.py", hook_event_name="UserPromptSubmit", session_id=sid, prompt=text)


# the guard
bash = lambda command: hook("guard.py", hook_event_name="PreToolUse", tool_name="Bash", tool_input={"command": command}).get("hookSpecificOutput", {})
assert bash("git push --force origin main")["permissionDecision"] == "ask" and not bash("git status")
long = "\n".join(f"tests/a.py::test_{i} PASSED" for i in range(500)) + "\n500 passed in 1.00s"
out = hook("guard.py", hook_event_name="PostToolUse", tool_name="Bash", tool_input={"command": "pytest -v"}, tool_response={"stdout": long, "stderr": "", "interrupted": False})
short = out["hookSpecificOutput"]["updatedToolOutput"]
assert "500 passed" in short["stdout"] and len(short["stdout"]) < 1000 and short["interrupted"] is False
edit = lambda f: hook("guard.py", hook_event_name="PreToolUse", tool_name="Edit", tool_input={"file_path": str(WORK / f)}).get("hookSpecificOutput", {})
assert "only in" in json.dumps(prompt("taskoutfit only src"))
assert edit("b.txt")["permissionDecision"] == "deny" and not edit("src/b.txt")
prompt("taskoutfit only off")
assert not edit("b.txt")
home.switch("guard", False)
assert not bash("git push --force origin main")
home.switch("guard", True)

# the last chat of a folder
prompt("make a price list for a bakery")
hook("taskoutfit.py", hook_event_name="Stop", last_assistant_message="The list is in prices.html. Left: the delivery prices.")
start = lambda sid, cwd=WORK, source="startup": json.dumps(hook("taskoutfit.py", hook_event_name="SessionStart", session_id=sid, source=source, cwd=str(cwd)))
assert "bakery" in start("c2") and "bakery" not in start("c1") and "bakery" not in start("c2", WORK / "src") and "bakery" not in start("c2", source="resume")
for text in ("continue the last chat", "продолжи прошлый чат"):
    assert "delivery prices" in json.dumps(prompt(text, "c2")), text
assert resume.file(WORK).stat().st_mode & 0o777 == 0o600
for i in range(5):
    resume.keep(str(WORK), "Claude Code", f"n{i}", f"request {i}", "")
assert [c["chat"] for c in json.loads(resume.file(WORK).read_text())["chats"]] == ["n4", "n3", "n2"]
home.switch("resume", False)
assert "request" not in resume.hint(str(WORK), "c9")
home.switch("resume", True)

# what was used: a repeated record counts once, an unknown model has no price
now = time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime())
row = lambda i, name, **u: json.dumps({"type": "assistant", "timestamp": now, "requestId": f"r{i}", "message": {"role": "assistant", "id": f"m{i}", "model": name, "usage": u}})
logs = CONFIG / "projects/p"
logs.mkdir(parents=True)
(logs / "a.jsonl").write_text("\n".join([
    row(1, "claude-" + "opus-5", input_tokens=1_000_000, output_tokens=1), row(1, "claude-" + "opus-5", input_tokens=1_000_000, output_tokens=100_000),
    row(2, "claude-" + "haiku-4-5-20251001", cache_read_input_tokens=10_000_000, cache_creation_input_tokens=2_000_000, cache_creation={"ephemeral_1h_input_tokens": 1_000_000}),
    row(3, "claude-" + "opus-9", input_tokens=5), "not json"]))
found = usage.report(1)
assert "opus 5             1" in found and "7.50" in found and "4.25" in found and "11.75" in found and "opus 9" in found.splitlines()[-2], found
assert "opus 5" in json.dumps(prompt("taskoutfit usage 1"))

# another plugin is switched off with the command of Claude Code, nothing is deleted, and it comes back
fake = TMP / "bin/claude"
fake.parent.mkdir()
fake.write_text(f'#!/bin/sh\necho "$@" >> "{TMP}/calls"\n[ "$3" != "caveman@x" ]\n')
fake.chmod(0o755)
os.environ["PATH"] = f"{fake.parent}{os.pathsep}{os.environ['PATH']}"
names = {"superpowers@obra": True, "caveman@x": True, "humanizer@y": False, "own@z": True}
(CONFIG / "settings.json").write_text(json.dumps({"enabledPlugins": names}))
(CONFIG / "plugins/installed_plugins.json").write_text(json.dumps({"plugins": {k: [] for k in names}}))
seen = switching.main(["look"])
assert "superpowers@obra (on)" in seen and "humanizer@y (off)" in seen and "own@z" not in seen and "->" in seen
out = switching.main(["off", "superpowers", "caveman", "humanizer", "own"])
assert "superpowers@obra: off" in out and out.count("\n! ") == 3, out
assert switching.main(["back"]).startswith("superpowers@obra: on") and "Nothing was switched off" in switching.main(["back"])
assert (TMP / "calls").read_text().split("\n")[:3] == ["plugin disable superpowers@obra", "plugin disable caveman@x", "plugin enable superpowers@obra"]
assert "skill taskoutfit:setup" in json.dumps(prompt("switch from superpowers to taskoutfit"))
page = ROOT / "docs/SWITCHING.md"
assert switching.table() in page.read_text(encoding="utf-8"), "docs/SWITCHING.md is out of date: python3 scripts/switching.py table"
print("ALL CORRECT")
