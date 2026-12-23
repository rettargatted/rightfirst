"""Changes to the person's own files: shown first, applied by the code, access never widened, undone byte for byte. No model, no network. Run: python3 tests/improve.py"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = Path(tempfile.mkdtemp()).resolve()
CFG = T / "my config"
os.environ.update(HOME=str(T / "user"), TASKOUTFIT_STATE=str(T / "state"), CLAUDE_CONFIG_DIR=str(CFG), TASKOUTFIT_TEST="1", TASKOUTFIT_CLAUDE="/nonexistent")
(T / "user").mkdir()


def run(*a, code=0, script="improve.py"):
    p = subprocess.run([sys.executable, str(ROOT / "scripts" / script), *map(str, a)], capture_output=True, text=True)
    assert p.returncode == code, (a, p.stdout, p.stderr)
    return p.stdout + p.stderr


def yes(*a):
    """Show, take the code, apply."""
    return run(*a, "--yes", re.search(r"--yes (\w{8})", run(*a))[1])


def tree():
    return {str(p.relative_to(CFG)): p.read_bytes() for p in CFG.rglob("*") if p.is_file() and "taskoutfit" not in p.relative_to(CFG).parts}


def put(name, body):
    f = CFG / name
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(body.encode())
    return f


draft = T / "draft.md"
md = put("CLAUDE.md", "# Mine\r\nAnswer briefly.\nAlways run the linter before a commit, please.\n@missing.md\nno newline at the end")
put("rules/a.md", "Always run the linter before a commit, please.\n")
skill = put("skills/tidy/SKILL.md", "---\nname: tidy\ndescription: Tidy.\nallowed-tools: Bash(ls *)\n---\nTidy up.\n")
sett = put("settings.json", '{"language": "de", "permissions": {"allow": ["Read"]}}')
put("plugins/x/skills/y/SKILL.md", "---\nname: y\n---\n")
start = tree()

# look only reads
s = run("look")
assert "same rule twice" in s and "missing.md" in s and "Skill tidy" in s and "result" in s and "answer" not in s.split("Nothing found about")[1].split("\n")[0]
assert tree() == start and not (CFG / "taskoutfit").exists()

# nothing without the code of what was shown
s = run("add")
assert "+## Working rules" in s and "Nothing was changed yet" in s and tree() == start
run("add", "--yes", code=1)
run("add", "--yes", "00000000", code=1)
code = re.search(r"--yes (\w{8})", s)[1]
put("CLAUDE.md", start["CLAUDE.md"].decode() + "\nnew line")
run("add", "--yes", code, code=1)  # the file changed after it was shown
assert "Working rules" not in md.read_text()
md.write_bytes(start["CLAUDE.md"])

# add, refresh, undo
yes("add")
body = md.read_bytes()
assert body.startswith(start["CLAUDE.md"]) and b"taskoutfit:start" in body
yes("add", "--topics", "files")
assert md.read_text().count("taskoutfit:start") == 1 and "Permanent deletion" in md.read_text() and "Begin with the result" not in md.read_text()
assert "CLAUDE.md" in run("undo") and tree() != start
run("undo", "--yes")
assert tree() == start

# the person writes on around the block: only the block goes
yes("add")
md.write_bytes(md.read_bytes() + b"my later line\n")
run("undo", "--yes")
assert md.read_bytes() == start["CLAUDE.md"] + b"my later line\n", md.read_bytes()
md.write_bytes(start["CLAUDE.md"])

# a skill: the text may change, the access may not
draft.write_text(skill.read_text().replace("description: Tidy.", "description: Tidies a folder. Use when the person asks to sort files."))
yes("change", skill, "--to", draft)
assert "Use when" in skill.read_text()
draft.write_text(skill.read_text().replace("Bash(ls *)", "Bash(*)"))
assert "tool access" in run("change", skill, "--to", draft, code=1)

# settings: ordinary keys only
draft.write_text('{"language": "en", "permissions": {"allow": ["Read"]}}')
yes("change", sett, "--to", draft)
for bad in ('{"language": "en", "permissions": {"allow": ["Bash"]}}', '{"language": "en"}', "{", '{"language": "en", "permissions": {"allow": ["Read"]}, "hooks": {}}'):
    draft.write_text(bad)
    run("change", sett, "--to", draft, code=1)

# places that are not ours to edit
draft.write_text("x")
for f in (CFG / "plugins/x/skills/y/SKILL.md", CFG / "skills/../plugins/x/skills/y/SKILL.md", T / "user/notes.md", CFG / "history.jsonl", T / "user/.zshrc"):
    run("change", f, "--to", draft, code=1)

# a project's own file; a file edited later is not overwritten
proj = T / "project/CLAUDE.md"
proj.parent.mkdir()
proj.write_text("old\n")
draft.write_text("better\n")
yes("change", proj, "--to", draft)
proj.write_text("better\nand mine\n")
s = run("undo", "--yes")
assert "was edited" in s and proj.read_text() == "better\nand mine\n" and tree() == start
left = re.search(r"earlier version: (.+)", s)[1]
assert Path(left).read_text() == "old\n"

# remove: returns everything, keeps the one copy nobody else has
yes("add")
s = run("remove", script="setup.py")
assert "goes back" in s
run("remove", "--yes", script="setup.py")
assert tree() == start and Path(left).read_text() == "old\n"
proj.write_text("better\n")
run("undo", "--yes")
assert proj.read_text() == "old\n"

# no CLAUDE.md at all: made and taken away; a link stays a link
md.unlink()
yes("add")
assert md.read_text().startswith("<!-- taskoutfit:start")
run("undo", "--yes")
assert not md.exists()
real = T / "dotfiles.md"
real.write_bytes(start["CLAUDE.md"])
md.symlink_to(real)
yes("add")
assert md.is_symlink() and b"taskoutfit" in real.read_bytes()
run("undo", "--yes")
assert md.is_symlink() and real.read_bytes() == start["CLAUDE.md"]

# removal after a change leaves no folder behind
run("backup", script="setup.py")
yes("add")
run("remove", "--yes", script="setup.py")
assert not (CFG / "taskoutfit").exists() and real.read_bytes() == start["CLAUDE.md"]
print("improve: all correct")
