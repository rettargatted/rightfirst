"""The plugins for other programs: files are up to date and complete, and the script answers each program in its documented form. No model calls."""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
TMP = Path(tempfile.mkdtemp())
os.environ.update(HOME=str(TMP / "home"), TASKOUTFIT_TEST="1")
os.environ.pop("CLAUDE_CONFIG_DIR", None)
import build

bad = []


def check(name, ok, got=""):
    if not ok:
        bad.append(name)
        print("WRONG", name, str(got)[:300])


check("plugin/ is up to date", not build.stale(), build.stale())

# every extension is laid out in a folder of its own, away from the repository
roots = {"plugin": TMP / "plugin"}
shutil.copytree(ROOT / "plugin", roots["plugin"])
for b in ("gemini", "qwen", "antigravity"):
    roots[b] = TMP / b
    build.lay(roots[b], build.branch(b))
for name, root in roots.items():
    for f in root.rglob("*.json"):
        json.loads(f.read_text(encoding="utf-8"))
    text = "".join(f.read_text(encoding="utf-8") for f in root.rglob("*.md") if f.name != "rules.md")
    check(f"{name}: no names that only Claude Code knows", not re.search(r"CLAUDE_PLUGIN_ROOT|taskoutfit:\w", text), re.findall(r".{30}(?:CLAUDE_PLUGIN_ROOT|taskoutfit:\w).{20}", text)[:3])
    check(f"{name}: skills", len(list(root.glob("skills/*/SKILL.md"))) == 5, list(root.glob("skills/*")))
for m, key in ((".codex-plugin", "hooks"), (".github/plugin", "hooks"), (".github/plugin", "agents"), (".cursor-plugin", "hooks"), (".cursor-plugin", "agents"), (".factory-plugin", "hooks")):
    d = json.loads((roots["plugin"] / m / "plugin.json").read_text())
    check(f"{m}: {key} exists", (roots["plugin"] / d[key]).exists())
    check(f"{m}: version", d["version"] == build.MAIN["version"])
for m in build.markets():
    d = json.loads((ROOT / m).read_text())["plugins"][0]["source"]
    check(f"{m}: source", (ROOT / (d if isinstance(d, str) else d["path"])).is_dir())

# the Claude Code plugin alone starts without the rest of the repository and stays within the limits of the plugin directory
alone = TMP / "directory"
build.lay(alone, build.branch("directory"))
files = [f for f in alone.rglob("*") if f.is_file()]
check("directory: at most 512 files, each under 256 KiB", len(files) <= 512 and max(f.stat().st_size for f in files) < 256 * 1024, len(files))
check("directory: no links to files that are not there", not re.search(r"\]\(docs/", (alone / "SECURITY.md").read_text(encoding="utf-8")))
r = subprocess.run([sys.executable, str(alone / "scripts/taskoutfit.py")], input=json.dumps({"hook_event_name": "UserPromptSubmit", "session_id": "d1", "prompt": "taskoutfit status"}), cwd=TMP,
                   env={**os.environ, "CLAUDE_CONFIG_DIR": str(TMP / "config"), "TASKOUTFIT_STATE": str(TMP / "state"), "TASKOUTFIT_TEST": "1"}, capture_output=True, text=True, timeout=30)
check("directory: the hook answers", r.returncode == 0 and "taskoutfit" in r.stdout and not r.stderr, r.stdout[:300] + r.stderr[-500:])


def hook(program, event, sid="s1", extra=None, **d):
    """Runs the command from the hook file of the program, the way the program would."""
    root = roots.get(program, roots["plugin"])
    file = {"gemini": "hooks/hooks.json", "qwen": "hooks/hooks.json", "antigravity": "hooks.json"}.get(program, f"hooks/{program}.json")
    hooks = json.loads((root / file).read_text())
    found = (hooks.get("hooks") or hooks["taskoutfit"])[event][0]
    found = found["hooks"][0] if "hooks" in found else found
    command = (found.get("command") or found.get("bash")).replace("${extensionPath}", str(root))
    env = {k: v for k, v in os.environ.items() if "PLUGIN" not in k}
    env.update({"codex": {"PLUGIN_ROOT": str(root), "PLUGIN_DATA": str(TMP / "data")}, "copilot": {"COPILOT_PLUGIN_ROOT": str(root)}, "cursor": {"CURSOR_PLUGIN_ROOT": str(root)},
                "qwen": {"QODER_PLUGIN_ROOT": str(root)}, "droid": {"DROID_PLUGIN_ROOT": str(root)}}.get(program, {}), **(extra or {}))
    ids = {"copilot": "sessionId", "cursor": "conversation_id", "antigravity": "conversationId"}
    r = subprocess.run(["sh", "-c", command], input=json.dumps({ids.get(program, "session_id"): sid, **d}), cwd=root if program == "antigravity" else TMP,
                       env=env, capture_output=True, text=True, timeout=30)
    check(f"{program} {event}: quiet and exit 0", r.returncode == 0 and not r.stderr, r.stderr)
    return json.loads(r.stdout) if r.stdout.strip() else {}


JOB, ASK, DONE = "make a landing page for a barber shop", "what is the capital of France?", "Ready.\n✓ Opened at 390 px; not checked: print."
transcript = TMP / "t.jsonl"


def written(answer):
    transcript.write_text("\n".join(json.dumps(x) for x in (
        {"type": "message", "message": {"role": "user", "content": [{"type": "text", "text": JOB}]}},
        {"type": "message", "message": {"role": "assistant", "content": [{"type": "text", "text": answer}]}})))
    return str(transcript)


# the programs with the answers of Claude Code
for p, start, prompt, stop, refuse in (("codex", "SessionStart", "UserPromptSubmit", "Stop", "block"), ("qwen", "SessionStart", "UserPromptSubmit", "Stop", "block"),
                                       ("droid", "SessionStart", "UserPromptSubmit", "Stop", "block"), ("gemini", "SessionStart", "BeforeAgent", "AfterAgent", "deny")):
    end = (lambda a: {"transcript_path": written(a)}) if p == "droid" else (lambda a: {"prompt_response": a}) if p == "gemini" else (lambda a: {"last_assistant_message": a})
    out = hook(p, start)["hookSpecificOutput"]
    check(f"{p}: rules", out["hookEventName"] == "SessionStart" and "How to work" in out["additionalContext"] and "✓" in out["additionalContext"], out)
    check(f"{p}: rules name a script of the plugin", "scripts/elsewhere.py" in out["additionalContext"] and "setup.py" not in out["additionalContext"])
    out = hook(p, prompt, prompt=JOB)["hookSpecificOutput"]
    check(f"{p}: card", out["hookEventName"] == prompt and "FIELD RULES" in out["additionalContext"], out)
    for path in re.findall(r"/\S+\.md", out["additionalContext"]):
        check(f"{p}: the detailed set exists", Path(path.rstrip(",")).is_file(), path)
    out = hook(p, stop, **end("The page is ready."))
    check(f"{p}: returned once", out.get("decision") == refuse and "✓" in out.get("reason", ""), out)
    check(f"{p}: not twice", not hook(p, stop, stop_hook_active=True, **end("Ready.")) and not hook(p, stop, **end("Ready.")))
    hook(p, prompt, sid="s2", prompt=JOB)
    check(f"{p}: checked work passes", not hook(p, stop, sid="s2", **end(DONE)))
    hook(p, prompt, sid="s3", prompt=JOB)
    check(f"{p}: a question to the person passes", not hook(p, stop, sid="s3", **end("Which city is the shop in?")))
    check(f"{p}: a question gets nothing", not hook(p, prompt, sid="s4", prompt=ASK) and not hook(p, stop, sid="s4", **end("Paris.")))
    out = hook(p, prompt, sid="s5", prompt="taskoutfit off")
    check(f"{p}: switched off without the model", out.get("decision") == refuse and "off" in out.get("reason", ""), out)
    check(f"{p}: off in this chat", not hook(p, prompt, sid="s5", prompt=JOB))

# Gemini CLI puts the text of the start hook before the first message of a chat
out = hook("gemini", "BeforeAgent", sid="first", prompt="<hook_context># How to work\n...</hook_context>\n\n" + JOB)
check("gemini: card for the first message", "FIELD RULES" in out.get("hookSpecificOutput", {}).get("additionalContext", ""), out)

# Copilot and VS Code
check("copilot: rules", "How to work" in hook("copilot", "sessionStart")["additionalContext"])
out = hook("copilot", "userPromptTransformed", prompt=JOB, transformedPrompt="<date/>\n" + JOB)["modifiedTransformedPrompt"]
check("copilot: the message is kept and the card added", out.startswith("<date/>\n" + JOB) and "FIELD RULES" in out, out)
out = hook("copilot", "agentStop", transcriptPath=written("The page is ready."), stopReason="end_turn", stop_hook_active=False)
check("copilot: returned", out.get("decision") == "block", out)
check("copilot: the return is not a new request", not hook("copilot", "userPromptTransformed", prompt=out["reason"], transformedPrompt=out["reason"]))
check("copilot: not twice", not hook("copilot", "agentStop", transcriptPath=written("Ready."), stop_hook_active=True) and not hook("copilot", "agentStop", transcriptPath=written("Ready.")))

# Cursor
check("cursor: rules", "How to work" in hook("cursor", "sessionStart")["additional_context"])
check("cursor: the message passes", hook("cursor", "beforeSubmitPrompt", prompt=JOB, user_email="person@example.com") == {"continue": True})
hook("cursor", "afterAgentResponse", text="The page is ready.")
out = hook("cursor", "stop", status="completed", loop_count=0)
check("cursor: returned", "✓" in out.get("followup_message", ""), out)
check("cursor: not twice", not hook("cursor", "stop", status="completed", loop_count=1))
hook("cursor", "beforeSubmitPrompt", sid="s2", prompt=JOB)
hook("cursor", "afterAgentResponse", sid="s2", text="Half")
check("cursor: an interrupted answer is left alone", not hook("cursor", "stop", sid="s2", status="aborted", loop_count=0))
out = hook("cursor", "beforeSubmitPrompt", sid="s3", prompt="taskoutfit off")
check("cursor: switched off without the model", out.get("continue") is False and out.get("user_message"), out)

# Antigravity
inside = lambda d: d.get("injectSteps", [{}])[0].get("systemMessage", {}).get("systemMessage", "")
check("antigravity: rules", "How to work" in inside(hook("antigravity", "SessionStart")))
check("antigravity: card", "FIELD RULES" in inside(hook("antigravity", "PreInvocation", lastUserInput=JOB)))
check("antigravity: once for a message", not hook("antigravity", "PreInvocation", lastUserInput=JOB))
check("antigravity: still at work", not hook("antigravity", "Stop", terminationReason="NO_TOOL_CALL", fullyIdle=False, transcriptPath=written("Ready.")))
out = hook("antigravity", "Stop", terminationReason="NO_TOOL_CALL", fullyIdle=True, transcriptPath=written("The page is ready."))
check("antigravity: returned", out.get("decision") == "continue", out)

# nothing personal is kept, a failure is silent for the message, unknown transcripts pass
kept = "".join(f.read_text() for f in TMP.rglob("*-s*.json"))
check("no email in the notes about chats", kept and "example.com" not in kept)
hook("droid", "UserPromptSubmit", sid="s9", prompt=JOB)
check("an unreadable transcript passes", not hook("droid", "Stop", sid="s9", transcript_path=str(TMP / "none")))
r = subprocess.run([sys.executable, str(roots["plugin"] / "scripts/elsewhere.py"), "codex", "prompt"], input="not json", capture_output=True, text=True)
check("a broken event passes", r.returncode == 0 and not r.stdout, r)


def cli(*a):
    return subprocess.run([sys.executable, str(roots["plugin"] / "scripts/elsewhere.py"), *a], capture_output=True, text=True)


# settings and memory without Claude Code
check("remember", "Saved" in cli("remember", "Prices are always written with the currency").stdout)
check("the correction is in the rules of every program", "with the currency" in hook("codex", "SessionStart", sid="n1")["hookSpecificOutput"]["additionalContext"])
r = cli("set", "--language", "German", "--pace", "economical", "--work", "texts, websites")
check("set", r.returncode == 0 and "German" in r.stdout, r)
check("the language is in the rules", "German" in hook("gemini", "SessionStart", sid="n2")["hookSpecificOutput"]["additionalContext"])
check("a part is switched off", cli("off", "fields").returncode == 0 and not hook("codex", "UserPromptSubmit", sid="n3", prompt=JOB), "")
check("and on", cli("on", "fields").returncode == 0 and hook("codex", "UserPromptSubmit", sid="n4", prompt=JOB))
check("unknown part", cli("off", "nonsense").returncode != 0)

# connected with install.py too: the rules are not given twice
rules = TMP / "home/.codex/AGENTS.md"
rules.parent.mkdir(parents=True, exist_ok=True)
rules.write_text("<!-- taskoutfit:start -->\nx\n<!-- taskoutfit:end -->\n")
check("no second copy of the rules", not hook("codex", "SessionStart", sid="n5"))

# OpenCode: the module is run by node with stand-ins for both versions of the program
if shutil.which("node"):
    (TMP / "oc.mjs").write_text("""
import plugin from "./plugin/opencode.js"
const out = { id: plugin.id }
const v1 = await plugin.server({})
const config = {}
await v1.config(config)
out.paths = config.skills.paths.length
out.agents1 = Object.keys(config.agent).sort()
const parts = [{ id: "prt_1", sessionID: "a", messageID: "m", type: "text", text: "JOB" }]
await v1["chat.message"]({ sessionID: "a" }, { message: {}, parts })
out.card1 = parts[1]
const system = { system: ["own"] }
await v1["experimental.chat.system.transform"]({ sessionID: "a" }, system)
out.system1 = system.system
const hooks = {}, skills = {}, agents = {}
await plugin.setup({
  skill: { transform: async (f) => f({ get: (id) => skills[id], add: (s) => (skills[s.id] = s) }) },
  agent: { transform: async (f) => f({ update: (id, g) => { agents[id] = { permissions: [] }; g(agents[id]) } }) },
  session: { hook: async (name, f) => (hooks[name] = f) },
})
await hooks.prompt({ sessionID: "b", prompt: { text: "JOB" } })
const event = { sessionID: "b", system: [] }
await hooks.context(event)
Object.assign(out, { system2: event.system, skills: Object.values(skills), agents2: agents })
console.log(JSON.stringify(out))
""".replace("JOB", JOB))
    r = subprocess.run(["node", str(TMP / "oc.mjs")], capture_output=True, text=True, timeout=60)
    check("opencode: runs", r.returncode == 0, r.stderr[-600:])
    if r.returncode == 0:
        d, names = json.loads(r.stdout), ["taskoutfit-checker", "taskoutfit-council", "taskoutfit-tester"]
        check("opencode 1: skills and agents", d["paths"] == 1 and d["agents1"] == names, d["agents1"])
        check("opencode 1: card", d["card1"]["synthetic"] and "FIELD RULES" in d["card1"]["text"] and d["card1"]["id"].startswith("prt"), d["card1"])
        check("opencode 1: rules", d["system1"][0] == "own" and "How to work" in d["system1"][1])
        check("opencode 2: rules and card", "How to work" in d["system2"][0]["text"] and "FIELD RULES" in d["system2"][1]["text"])
        check("opencode 2: skills and agents", len(d["skills"]) == 5 and all(s["name"] and s["description"] and s["content"] for s in d["skills"])
              and sorted(d["agents2"]) == names and all(a["permissions"][0]["effect"] == "deny" for a in d["agents2"].values()))
else:
    print("node is not installed: the OpenCode module was not run")

shutil.rmtree(TMP, ignore_errors=True)
print("plugins:", "all correct" if not bad else f"{len(bad)} wrong")
sys.exit(bool(bad))
