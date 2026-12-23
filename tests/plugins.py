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

# a dangerous command: the program asks the person, or the command waits for their yes
RISK, SAFE = "git push --force origin main", "ls -la"
LONG = "\n".join(f"tests/test_{i}.py::test_case_{i} PASSED [{i}%]" for i in range(400)) + "\n400 passed in 3.21s"
CALLS = {  # event before, event after, the call as the program describes it
    "codex": ("PreToolUse", "PostToolUse", lambda c: {"tool_name": "Bash", "tool_input": {"command": c}}),
    "qwen": ("PreToolUse", "PostToolUse", lambda c: {"tool_name": "run_shell_command", "tool_input": {"command": c}}),
    "droid": ("PreToolUse", "", lambda c: {"tool_name": "Execute", "tool_input": {"command": c}}),
    "gemini": ("BeforeTool", "AfterTool", lambda c: {"tool_name": "run_shell_command", "tool_input": {"command": c}}),
    "copilot": ("preToolUse", "postToolUse", lambda c: {"toolName": "bash", "toolArgs": json.dumps({"command": c})}),
    "cursor": ("beforeShellExecution", "", lambda c: {"command": c}),
    "antigravity": ("PreToolUse", "PostToolUse", lambda c: {"toolCall": {"id": "1", "name": "run_command", "args": {"CommandLine": c}}}),
}
said = lambda out: out.get("decision") or out.get("permission") or out.get("permissionDecision") or out.get("hookSpecificOutput", {}).get("permissionDecision")
PROMPT = {"gemini": "BeforeAgent"}
for p, (first, after, call) in CALLS.items():
    ask = p in ("copilot", "cursor", "antigravity", "qwen")
    check(f"{p}: a harmless command passes", not hook(p, first, sid="g1", cwd=str(TMP), **call(SAFE)))
    out = hook(p, first, sid="g1", cwd=str(TMP), **call(RISK))
    check(f"{p}: a dangerous command is held", said(out) == ("ask" if ask else "deny"), out)
    if not ask:
        prompt = PROMPT.get(p, "UserPromptSubmit")
        hook(p, prompt, sid="g1", prompt="no, leave it")
        check(f"{p}: a no keeps it held", said(hook(p, first, sid="g1", cwd=str(TMP), **call(RISK))) == "deny")
        hook(p, prompt, sid="g1", prompt="yes, push it")
        check(f"{p}: a yes does not free another command", said(hook(p, first, sid="g1", cwd=str(TMP), **call("git push --force origin release"))) == "deny")
        check(f"{p}: a yes frees the command", not hook(p, first, sid="g1", cwd=str(TMP), **call(RISK)))
        check(f"{p}: once", said(hook(p, first, sid="g1", cwd=str(TMP), **call(RISK))) == "deny")
    if after:
        result = {"copilot": {"toolResult": {"resultType": "success", "textResultForLlm": LONG}}, "antigravity": {"result": LONG}, "codex": {"tool_response": LONG}}.get(p, {"tool_response": {"llmContent": LONG}})
        out = json.dumps(hook(p, after, sid="g1", **call("pytest"), **result))
        check(f"{p}: a long output is shortened", out.count("PASSED") < 100 and "400 passed" in out, out)
out = hook("copilot", "preToolUse", sid="g2", tool_name="run_in_terminal", tool_input={"command": RISK}, cwd=str(TMP))
check("copilot: the chat of VS Code is answered in its form", out["hookSpecificOutput"]["permissionDecision"] == "ask", out)

# work only in one folder
(TMP / "src").mkdir()
hook("cursor", "beforeSubmitPrompt", sid="l1", prompt="taskoutfit only src", workspace_roots=[str(TMP)])
write = lambda f: hook("cursor", "preToolUse", sid="l1", tool_name="Write", tool_input={"file_path": str(TMP / f)}, cwd=str(TMP))
check("only: another folder is refused, the chosen one is not", said(write("other/a.txt")) == "deny" and not write("src/a.txt"))

# the model: Gemini CLI moves a simple question from Pro to Flash
model = lambda sid, name: hook("gemini", "BeforeModel", sid=sid, llm_request={"model": name}).get("hookSpecificOutput", {}).get("llm_request", {}).get("model")
hook("gemini", "BeforeAgent", sid="m1", prompt=ASK)
check("gemini: a simple question goes to Flash", model("m1", "gemini-pro") == "flash" and model("m1", "gemini-flash") is None)
hook("gemini", "BeforeAgent", sid="m1", prompt=JOB)
check("gemini: work goes back to the model of the person", model("m1", "gemini-pro") is None)
hook("gemini", "BeforeAgent", sid="m1", prompt=ASK)
check("gemini: and the chat does not jump between models", model("m1", "gemini-pro") is None)
for p, event in (("codex", "UserPromptSubmit"), ("copilot", "userPromptTransformed"), ("cursor", "beforeSubmitPrompt"), ("qwen", "UserPromptSubmit"), ("droid", "UserPromptSubmit"), ("gemini", "BeforeAgent")):
    out = json.dumps(hook(p, event, sid="m2", prompt="taskoutfit status", transformedPrompt="taskoutfit status"))
    check(f"{p}: the status speaks of the model only where taskoutfit chooses it", "command guard" in out.lower() or "guard" in out, out)
    check(f"{p}: no word on the model where a plugin cannot choose it", (p == "gemini") == ("Choice of the model" in out) and "/model" not in out and (p == "gemini" or "model choice" not in out and "less expensive" not in out), out)
for p in ("codex", "qwen", "droid", "copilot", "cursor", "antigravity"):
    first = {"copilot": "sessionStart", "cursor": "sessionStart"}.get(p, "SessionStart")
    ask = {"copilot": "userPromptTransformed", "cursor": "beforeSubmitPrompt", "antigravity": "PreInvocation"}.get(p, "UserPromptSubmit")
    out = json.dumps([hook(p, first, sid="m3", source="startup"), hook(p, ask, sid="m3", prompt=ASK, transformedPrompt=ASK, lastUserInput=ASK)])
    check(f"{p}: the model is left alone", "/model" not in out and "Choice of the model" not in out and '"model"' not in out and "systemMessage\": \"taskoutfit" not in out, out)

# other languages: the model chooses the card, a yes and a no are understood, nothing is moved to a smaller model
OTHER = {"uk": ("Зроби сторінку для кав'ярні з меню", "так, видаляй", "ні, не треба", "Перевірено: сторінку відкрито."), "zh": ("帮我的咖啡店做一个带菜单的网页", "是的", "不要删除", "已检查：页面可以打开。"),
         "es": ("Haz una página para mi cafetería con el menú", "sí, adelante", "sí, pero no lo borres", "Comprobado: la página se abre."), "pt": ("Faça uma página para a minha cafeteria", "sim", "não, deixa", "Verificado: a página abre."),
         "fr": ("Fais une page pour mon café avec la carte", "oui, vas-y", "non, laisse", "Vérifié : la page s'ouvre."), "de": ("Erstelle eine Seite für mein Café mit Karte", "ja, mach das", "ja, aber nicht jetzt", "Geprüft: Die Seite öffnet sich."),
         "ja": ("カフェのメニュー付きページを作ってください", "はい", "いいえ、やめて", "確認済み：ページが開きます。"), "ko": ("카페 메뉴가 있는 페이지를 만들어 주세요", "네, 진행해", "아니요", "확인했습니다: 페이지가 열립니다."),
         "hi": ("मेरे कैफ़े के लिए मेनू वाला पेज बनाओ", "हाँ", "नहीं, मत करो", "जाँच की गई: पेज खुलता है।"), "it": ("Crea una pagina per il mio bar con il menù", "sì, procedi", "sì, ma non adesso", "Verificato: la pagina si apre.")}
import elsewhere, words
for lang, (job, yes, no, done) in OTHER.items():
    out = json.dumps(hook("codex", "UserPromptSubmit", sid=f"o-{lang}", prompt=job), ensure_ascii=False)
    check(f"{lang}: a card can be chosen", "FIELD RULES" in out, out)
    listed = re.search(r"tasks is in (\S+professions\.md)", out)
    check(f"{lang}: the list of cards exists", not listed or Path(listed[1]).is_file(), out)
    check(f"{lang}: the model of the person stays", elsewhere.need(job + "?", False) != "simple")
    check(f"{lang}: yes and no", words.YES.match(yes) and not words.YES.match(no), (yes, no))
    check(f"{lang}: the line about the check is recognised", elsewhere.SAID.search(done), done)
check("other languages: a question gets no list", not hook("codex", "UserPromptSubmit", sid="o1", prompt="¿Cuál es la capital de Francia?"))
check("English and Russian are not taken for another language", not any(map(words.other_language, (JOB, ASK, "Сделай страницу для кофейни", "Write a letter to a café"))))
hook("codex", "PreToolUse", sid="o2", cwd=str(TMP), tool_name="Bash", tool_input={"command": RISK})
hook("codex", "UserPromptSubmit", sid="o2", prompt="sí, pero no lo borres")
check("es: a yes with a but keeps the command held", said(hook("codex", "PreToolUse", sid="o2", cwd=str(TMP), tool_name="Bash", tool_input={"command": RISK})) == "deny")
hook("codex", "UserPromptSubmit", sid="o2", prompt="sí, adelante")
check("es: a yes frees it", not hook("codex", "PreToolUse", sid="o2", cwd=str(TMP), tool_name="Bash", tool_input={"command": RISK}))

# a new chat is told about the last one, "continue" brings it
hook("codex", "UserPromptSubmit", sid="r1", prompt=JOB, cwd=str(TMP / "shop"))
hook("codex", "Stop", sid="r1", cwd=str(TMP / "shop"), last_assistant_message="The page has a price list. Left: the map. ✓ opened.")
start = hook("codex", "SessionStart", sid="r2", source="startup", cwd=str(TMP / "shop"))["hookSpecificOutput"]["additionalContext"]
check("the last chat is mentioned in its folder only", "barber" in start and "barber" not in hook("codex", "SessionStart", sid="r3", source="startup", cwd=str(TMP / "else"))["hookSpecificOutput"]["additionalContext"], start[-300:])
out = json.dumps(hook("codex", "UserPromptSubmit", sid="r2", prompt="continue the last chat", cwd=str(TMP / "shop")))
check("continue the last chat", "Left: the map" in out, out)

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
check("usage", cli("usage").returncode == 0, cli("usage"))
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
const M = (id, input, release_date, context = 200000) => ({ id, status: "active", tool_call: true, cost: { input, output: input * 5 }, limit: { context }, release_date })
const list = [M("claude-opus-x", 5, "2026-05-01"), M("claude-sonnet-x", 3, "2026-05-01"), M("claude-sonnet-old", 3, "2025-05-01"), M("claude-haiku-x", 1, "2026-05-01")]
const client = { config: { providers: async () => ({ data: { providers: [{ id: "anthropic", models: Object.fromEntries(list.map((m) => [m.id, m])) }] } }) } }
const v1 = await plugin.server({ client, directory: process.cwd() })
const chosen = async (sessionID, modelID, text) => {
  const message = { model: { providerID: "anthropic", modelID } }
  await v1["chat.message"]({ sessionID }, { message, parts: [{ id: "prt_1", sessionID, messageID: "m", type: "text", text }] })
  return message.model.modelID
}
out.models1 = [await chosen("m1", "claude-opus-x", "JOB"), await chosen("m2", "claude-sonnet-x", "JOB"), await chosen("m3", "claude-sonnet-x", "ASK"), await chosen("m4", "claude-opus-x", "Check this contract carefully: JOB"), await chosen("m5", "unknown", "ASK")]
const refused = (f) => f.then(() => false, (e) => e.message)
out.held1 = await refused(v1["tool.execute.before"]({ tool: "bash", sessionID: "a", callID: "1" }, { args: { command: "RISK" } }))
out.passed1 = await refused(v1["tool.execute.before"]({ tool: "bash", sessionID: "a", callID: "1" }, { args: { command: "ls" } }))
const result = { title: "", output: LONG, metadata: {} }
await v1["tool.execute.after"]({ tool: "bash", sessionID: "a", callID: "1", args: { command: "pytest" } }, result)
out.short1 = result.output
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
const tools = {}, hooks = {}, skills = {}, agents = {}
await plugin.setup({
  skill: { transform: async (f) => f({ get: (id) => skills[id], add: (s) => (skills[s.id] = s) }) },
  agent: { transform: async (f) => f({ update: (id, g) => { agents[id] = { permissions: [] }; g(agents[id]) } }) },
  session: { hook: async (name, f) => (hooks[name] = f) },
  tool: { hook: async (name, f) => (tools[name] = f) },
  model: { transform: async (f) => f({ list: () => list.map((m) => ({ ...m, providerID: "anthropic", enabled: true, capabilities: { tools: true }, cost: [m.cost], time: { released: Date.parse(m.release_date) } })) }) },
})
await hooks.prompt({ sessionID: "b", prompt: { text: "JOB" } })
const resolve = async (kind) => {
  const e = { sessionID: "b", kind, model: { providerID: "anthropic", id: "claude-opus-x" } }
  await hooks["experimental.model.resolve"](e)
  return e.model.id
}
out.models2 = [await resolve("primary"), await resolve("title")]
out.held2 = await refused(tools["execute.before"]({ tool: "shell", sessionID: "b", input: { command: "RISK" } }))
const done = { tool: "shell", sessionID: "b", status: "completed", input: { command: "pytest" }, result: { content: [{ type: "text", text: LONG }] } }
await tools["execute.after"](done)
out.short2 = done.result.content[0].text
const event = { sessionID: "b", system: [] }
await hooks.context(event)
Object.assign(out, { system2: event.system, skills: Object.values(skills), agents2: agents })
console.log(JSON.stringify(out))
""".replace("JOB", JOB).replace("ASK", ASK).replace("RISK", RISK).replace("LONG", json.dumps(LONG)))
    r = subprocess.run(["node", str(TMP / "oc.mjs")], capture_output=True, text=True, timeout=60)
    check("opencode: runs", r.returncode == 0, r.stderr[-600:])
    if r.returncode == 0:
        d, names = json.loads(r.stdout), ["taskoutfit-checker", "taskoutfit-council", "taskoutfit-tester"]
        check("opencode 1: skills and agents", d["paths"] == 1 and d["agents1"] == names, d["agents1"])
        check("opencode 1: card", d["card1"]["synthetic"] and "FIELD RULES" in d["card1"]["text"] and d["card1"]["id"].startswith("prt"), d["card1"])
        check("opencode 1: rules", d["system1"][0] == "own" and "How to work" in d["system1"][1])
        check("opencode 1: model", d["models1"] == ["claude-sonnet-x", "claude-sonnet-x", "claude-haiku-x", "claude-opus-x", "unknown"], d["models1"])
        check("opencode 2: model", d["models2"] == ["claude-sonnet-x", "claude-opus-x"], d["models2"])
        check("opencode: dangerous commands", d["held1"] and d["held2"] and d["passed1"] is False, d["held1"])
        check("opencode: long outputs", all("400 passed" in d[k] and d[k].count("PASSED") < 100 for k in ("short1", "short2")), d["short1"])
        check("opencode 2: rules and card", "How to work" in d["system2"][0]["text"] and "FIELD RULES" in d["system2"][1]["text"])
        check("opencode 2: skills and agents", len(d["skills"]) == 5 and all(s["name"] and s["description"] and s["content"] for s in d["skills"])
              and sorted(d["agents2"]) == names and all(a["permissions"][0]["effect"] == "deny" for a in d["agents2"].values()))
else:
    print("node is not installed: the OpenCode module was not run")

shutil.rmtree(TMP, ignore_errors=True)
print("plugins:", "all correct" if not bad else f"{len(bad)} wrong")
sys.exit(bool(bad))
