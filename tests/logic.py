"""Checks the code without calling a model: levels, order of stages, limits, commands. Run: python3 tests/logic.py"""
import io, json, os, subprocess, sys, tempfile, time
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.update(TASKOUTFIT_STATE=tempfile.mkdtemp(), CLAUDE_CONFIG_DIR=tempfile.mkdtemp(), TASKOUTFIT_TEST="1", TASKOUTFIT_CLAUDE="/nonexistent")
for k in [k for k in os.environ if k.startswith("CLAUDE_PLUGIN_OPTION_")]:
    del os.environ[k]
sys.path.insert(0, str(ROOT / "scripts"))
import home, intake, taskoutfit as r

home.save({"asked": 1})  # the first setup has its own tests in tests/setup.py

BAD = "**VERDICT:** ERRORS"


def ev(name, **d):
    b = io.StringIO()
    with redirect_stdout(b):
        try:
            {"a": r.on_agent, "s": r.on_stop, "b": r.on_session, "p": r.on_prompt}[name](d, "x")
        except SystemExit:
            pass
    return json.loads(b.getvalue() or "{}")


def start(level):
    c = r.Chat("x")
    c.s = dict(active=True, level=level, done=[], blocks=0, worker=False, t=0)
    c.save()


def agent(who, text="VERDICT: CLEAN"):
    return ev("a", agent_type="taskoutfit:" + who, last_assistant_message=text)


def stop(**d):
    return ev("s", **d).get("reason", "")


# labels -> level
for a, n in {"NONE LOW": 0, "NONE HIGH": 0, "SMALL LOW": 0, "SMALL HIGH": 2, "NORMAL LOW": 1, "NORMAL HIGH": 2, "LARGE LOW": 3,
             "LARGE HIGH": 4, "no idea": 1, "LARGE LOW SIMPLER": 1, "LARGE HIGH SIMPLER": 2, "NONE LOW SIMPLER": 0, "SMALL LOW SIMPLER": 0,
             "NONE HIGH CAREFUL": 2, "NORMAL LOW CAREFUL": 2, "LARGE LOW, CAREFUL": 4}.items():
    assert r.level_of(a)[0] == n, a
for a, yes in {"CREATE BIG 1": 1, "CREATE MEDIUM 3": 0, "CREATE SMALL 0": 0, "PROJECT BIG 0": 1, "FIX SMALL 0": 0, "hm": 0}.items():
    assert intake.need_brief(a) == bool(yes), a

# order of stages
start(1); assert not stop() and not r.Chat("x").s["active"]
start(2); assert "taskoutfit:checker" in stop(); agent("checker", BAD); assert not stop()
start(3); assert "taskoutfit:checker" in stop(); agent("checker", BAD); assert "taskoutfit:tester" in stop(); agent("tester", BAD)
assert "retest" in stop(); agent("tester", BAD); assert not stop()
# only minor points need no retest, one important point does
start(3); agent("checker"); agent("tester", "1. [minor] a typo\n" + BAD); assert not stop()
start(3); agent("checker"); agent("tester", "1. [minor] a typo\n2. [important] loses data\n" + BAD); assert "retest" in stop()
start(4); agent("checker"); agent("tester"); assert "0 of 3" in stop()
for _ in range(3): agent("council", "x")
assert "VOTE" in stop()
for _ in range(3): agent("council", "for: 1")
assert "after the council" in stop(); agent("tester"); assert not stop()

# the worker cannot finish before its stages; after it the main chat runs nothing more
start(3); agent("checker"); assert "taskoutfit:tester" in agent("worker", "done")["reason"]; agent("tester"); assert agent("worker", "done") == {}
assert r.Chat("x").s["worker"] and not stop()
# waiting is not finishing
start(2); assert not stop(background_tasks=[{"id": "1"}]) and not stop(last_assistant_message="Two ways.\n**Which colour?**")
assert r.Chat("x").s["active"]
ev("a", agent_type="Explore", last_assistant_message=""); assert r.Chat("x").s["done"] == []
ev("p", prompt="stop"); assert not stop()
# the guard against an endless loop
start(2); n = 0
while stop(): n += 1
assert n == r.SAME and not r.Chat("x").s["active"]  # the agent does not start: the chat finishes by itself

# what each request needs of the model; hooks/model.js picks the model
FILE = home.CONFIG / "taskoutfit/model/x"
def model(need, fresh=False, **was):
    c = r.Chat("x"); c.s = dict(was); r.choose_model(c, need, fresh)
    return FILE.read_text() if FILE.exists() else ""
now = int(time.time())
assert [model(n, True) for n in (0, 1, 2, 3, None)] == ["simple", "ordinary", "important", "hardest", "ordinary"]
assert model(None) == "hardest" and model(0) == "hardest"  # a chat begun without this part stays on the person's model
assert model(2, model="simple", asked=now) == "important" and model(None, model="simple", asked=now) == "ordinary"
assert model(1, model="important", asked=now) == "important" and model(1, model="important", asked=now - 4000) == "ordinary"  # down only after a pause
assert model(None, model="important", asked=now - 4000) == "important" and model(0, model="ordinary", asked=now - 4000) == "ordinary"
assert model(1, model="opus", asked=now) == "hardest" and model(1, model="sonnet", asked=now) == "ordinary"  # as version 0.8.0 wrote it
FILE.write_text("own"); assert model(1, True) == "own" and r.Chat("x").s["model"] == "own"; FILE.unlink()  # chosen by the person: stays
home.save({"asked": 1, "pace": "careful"}); assert model(1, True) == ""
home.save({"asked": 1, "parts": {"model": False}}); assert model(1, True) == ""
home.save({"asked": 1})
ev("b", source="startup", model="claude-fable-x[1m]"); ON = FILE.with_name("x.on")
assert r.runs_on(r.Chat("x")) == "fable" and r.runs_on(r.Chat("nobody")) == ""
assert 'model "fable"' in r.orders(4, on="fable") and 'model "sonnet"' in r.orders(3, on="fable") and 'model "opus"' in r.orders(4, on="opus")

# the note about the switch that does not work appears once, and only if the model of the chat answered although another one was chosen
def tip(used, need="ordinary", on=""):
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
        f.write('{"message": {"model": "claude-%s"}}\n' % used)
    ON.write_text(on or used.split("-")[0])
    c = r.Chat("x"); c.s = dict(model=need); c.save()
    return ev("s", transcript_path=f.name).get("systemMessage", "")
again = lambda: (r.STATE / "model-named").unlink()
assert not tip("sonnet-x") and not tip("sonnet-x", on="opus") and not tip("opus-x", "important") and not tip("haiku-x", "simple", "sonnet")
assert "/model sonnet" in tip("opus-x") and not tip("opus-x"); again()
assert "/model haiku" in tip("sonnet-x", "simple"); again()
assert "/model fable returns" in tip("fable-x")
assert "Work lean" in ev("b", source="startup")["hookSpecificOutput"]["additionalContext"]

# control in ordinary words; the model is replaced
# The profession named by the model counts only when the words found nothing.
assert [n for n, _, _ in r.field_rules("прокачай мне хвост", "NORMAL LOW\nCARD: carpenter")] == ["carpenter"]
assert r.field_rules("прокачай мне хвост", "NORMAL LOW\nCARD: none") == [] and r.field_rules("прокачай мне хвост", "NORMAL LOW") == []
assert [n for n, _, _ in r.field_rules("write a press release", "NORMAL LOW\nCARD: carpenter")] == ["pr"]
assert [n for n, _, _ in r.field_rules("собери таблицу в excel", "SMALL LOW\nCARD: accountant")] == ["data", "accountant"]
assert not r.card_names("сделай сайт") and not r.card_names("write a press release") and "carpenter" in r.card_names("прокачай мне хвост")
assert r.level_of("NORMAL HIGH\nCARD: carpenter")[0] == 2

real = intake.ask_model, intake.worth, intake.draft
note = lambda t: ev("p", prompt=t).get("hookSpecificOutput", {}).get("additionalContext", "")


def model(mark, need=False):
    def ask(*a):
        if isinstance(mark, Exception): raise mark
        return mark
    intake.ask_model, intake.worth, intake.draft = ask, lambda *a: need, lambda *a: ("BRIEF", "make it")


def live(level, age=0):
    start(level); c = r.Chat("x"); c.s["t"] = int(time.time()) - age; c.save()


model("NONE LOW SIMPLER"); live(3); assert "hand over what is done" in note("enough checking, give me what you have"); assert not stop()
model("NONE LOW"); live(3); agent("checker"); assert "taskoutfit:tester" in note("go on from where you stopped"); assert "taskoutfit:tester" in stop()
for t in ("continue", "да"): live(3); assert "taskoutfit:checker" in note(t), t
live(3, r.OLD + 9); assert "just answer" in note("hello"); assert not stop()
model("NONE HIGH CAREFUL"); live(1); assert "level 2" in note("this matters, check everything in there"); assert "taskoutfit:checker" in stop()
model("LARGE LOW SIMPLER", True); live(1); assert not note("throw together a quick website")  # an ordinary small job is left to the chat
chooses, r.chooses = r.chooses, lambda: False; live(1); t = note("throw together a quick website"); r.chooses = chooses; assert "level 1" in t and "BRIEF (" not in t  # whoever asked for quality gets the rules there too
model(TimeoutError()); live(1); a = ev("p", prompt="make me a website for a bakery")
assert "level 1" in a["hookSpecificOutput"]["additionalContext"] and "could not determine" in a["systemMessage"]
intake.ask_model, intake.worth, intake.draft = real
for t, off in {"taskoutfit off": 1, "taskoutfit on": 0, "turn off taskoutfit": 1, "turn taskoutfit on": 0, "disable taskoutfit.": 1, "Enable taskoutfit!": 0,
               "отключи конвейер": 1, "включи taskoutfit": 0}.items():
    assert "this chat" in ev("p", prompt=t).get("reason", ""), t; assert r.Chat("x").s["off"] == bool(off), t
for t in ("taskoutfit off the shelf", "turn on taskoutfit in the slides", "why is taskoutfit off"): assert not r.SWITCH.match(t), t
ev("p", prompt="stop")

# commands answer without a model (there is none here)
assert "off in this chat" in ev("p", prompt="taskoutfit off")["reason"] and ev("p", prompt="make me a big website please") == {}
assert "on in this chat" in ev("p", prompt="конвейер вкл")["reason"]
assert "off in all" in ev("p", prompt="taskoutfit off everywhere")["reason"] and "still off" in ev("p", prompt="taskoutfit on")["reason"]
assert "on in all" in ev("p", prompt="taskoutfit on everywhere")["reason"]
assert "claude command: not found" in ev("p", prompt="taskoutfit status")["reason"]
for quiet in ("/help", "<task-notification>x", "yes", "ok", "taskoutfit 0: rename the folder", "taskoutfit:"):
    assert ev("p", prompt=quiet) == {}, quiet

# settings
os.environ["CLAUDE_PLUGIN_OPTION_MODE"] = "manual"; assert ev("p", prompt="make me a big website please") == {}
os.environ["CLAUDE_PLUGIN_OPTION_BRIEF"] = "false"
told = lambda msg: ev("p", prompt=msg)["hookSpecificOutput"]["additionalContext"]
task_file = lambda text: Path(text.split("TASK IN FILE (read it whole first): ")[1].split("\n")[0]).read_text(encoding="utf-8")
light, second, heavy = (told(f"taskoutfit {n}: make me a landing page") for n in (1, 2, 3))
assert "do it yourself in this chat" in light and "taskoutfit:worker" not in light and "websites.md" in light and "`taskoutfit:checker`" not in light
os.environ["CLAUDE_PLUGIN_OPTION_MODE"] = "auto"; assert all("HOW TO WORK" in told(f"taskoutfit {n}: make me a landing page") for n in (1, 3)); os.environ["CLAUDE_PLUGIN_OPTION_MODE"] = "manual"  # the rules of work come with the job
assert "`taskoutfit:checker` once" in second and "{" not in light + second + heavy
assert 'model "sonnet"' in heavy and "websites.md" not in heavy  # the worker gets the rules from the file, the chat does not pay for them
task = task_file(heavy); assert "make me a landing page" in task and "websites.md" in task
check = Path(task.split("FOR THE CHECKERS: ")[1].strip()); assert "| LCP, CLS |" in check.read_text(encoding="utf-8")
assert "FIRST DRAFT READY" in heavy and "FIRST DRAFT READY" not in light + told("taskoutfit 3: write a telegram bot")
os.environ["CLAUDE_PLUGIN_OPTION_FIRST_DRAFT_FOR"] = "none"; assert "FIRST DRAFT READY" not in told("taskoutfit 3: make me a landing page")
del os.environ["CLAUDE_PLUGIN_OPTION_FIRST_DRAFT_FOR"]
os.environ["CLAUDE_PLUGIN_OPTION_FIELD_RULES"] = "false"; assert "FIELD RULES" not in task_file(told("taskoutfit 3: make me a landing page"))
assert "METHOD, " not in told("taskoutfit 1: the kitchen tap is leaking")
del os.environ["CLAUDE_PLUGIN_OPTION_FIELD_RULES"]
# Skill sets: found by the name of a profession or by a task, the lightest first; none is a normal answer.
import tools
assert tools.packs("School teacher")[0]["name"] == "teacher" and [k["name"] for k in tools.packs("accountant")[1]] == ["month-end-closer", "finance"] and tools.packs("plumber")[1] == [] and tools.packs("zzz") == (None, [])
# A profession card arrives as text with one method, without its sources, so nobody opens a file for it.
for card in (told("taskoutfit 1: the kitchen tap is leaking"), task_file(told("taskoutfit 3: the kitchen tap is leaking"))):
    assert "FIELD RULES, Plumber (" in card and card.count("METHOD, ") == 1 and "Checks:" in card and "## Sources" not in card and "Other methods, open only" in card
assert "METHOD, " not in told("taskoutfit 3: the kitchen tap is leaking")  # the worker has it, the chat does not pay for it
os.environ["CLAUDE_PLUGIN_OPTION_WORKER_MODEL"] = "haiku"; assert 'model "haiku"' in r.orders(3) and 'model "opus"' in r.orders(4); del os.environ["CLAUDE_PLUGIN_OPTION_WORKER_MODEL"]
rules = Path(os.environ["TASKOUTFIT_STATE"]) / "rules.md"; rules.write_text("Metric units. api_key = abcdef123456")
os.environ["CLAUDE_PLUGIN_OPTION_RULES_FILE"] = str(rules); assert str(rules) in told("taskoutfit 1: make me a page") and str(rules) in task_file(told("taskoutfit 3: make me a page"))
ctx = intake.known("x", str(ROOT), "", str(rules)); assert "Metric units" in ctx and "abcdef" not in ctx and "CURRENT PROJECT" in ctx

# old chats are removed, fresh ones stay
old = r.STATE / "chats/old"; old.mkdir(); os.utime(old, (time.time() - 40 * 86400,) * 2); r.tidy()
assert not old.exists() and (r.STATE / "chats/x").exists()

# six agents finishing at the same moment, as real processes: no mark is lost
start(4)
ps = [subprocess.Popen([sys.executable, str(ROOT / "scripts/taskoutfit.py")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) for _ in range(6)]
for p in ps: p.stdin.write(json.dumps(dict(hook_event_name="SubagentStop", session_id="x", agent_type="taskoutfit:council", last_assistant_message="x"))); p.stdin.close()
for p in ps: p.wait()
assert len(r.Chat("x").s["done"]) == 6, r.Chat("x").s["done"]

# a broken input or a missing model lets the message through
for bad, says in (("not json", "processed without it"), (json.dumps(dict(hook_event_name="UserPromptSubmit", session_id="y", prompt="taskoutfit: make me a page")), "could not determine")):
    p = subprocess.run([sys.executable, str(ROOT / "scripts/taskoutfit.py")], input=bad, capture_output=True, text=True)
    assert p.returncode == 0 and says in p.stdout, p

# the worker's copy of the stages is the same as the file for the main chat
assert (ROOT / "prompts/stages.md").read_text(encoding="utf-8").strip() in (ROOT / "agents/worker.md").read_text(encoding="utf-8")
print("logic: all correct")
