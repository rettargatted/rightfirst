#!/usr/bin/env python3
"""Makes the plugins for other programs from the same rules, skills and cards that Claude Code gets.

build.py                     renews plugin/, the marketplace files (Codex, Copilot, VS Code, Cursor, OpenCode, Factory Droid) and docs/i18n/
build.py --check             says whether they are up to date
build.py --branch <name> <new folder>   the extension for gemini, qwen or antigravity: these programs read it from the root of a repository;
                                        directory: the Claude Code plugin alone, for the plugin directory of Anthropic"""
import json, re, shutil, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import connect, fields, home

ROOT = home.ROOT
MAIN = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
ABOUT = {k: MAIN[k] for k in ("name", "version", "description", "author", "license")}
REPO = "https://github.com/rettargatted/taskoutfit"
SHORT = "Defines the task, applies the rules of the relevant profession and verifies the result before it is reported as complete"
SCRIPTS = ("commands.py", "connect.py", "elsewhere.py", "fields.py", "guard.py", "home.py", "resume.py", "screenshot.sh", "usage.py", "words.py")
AGENTS = {
    "checker": "Compares a finished result with the request point by point and looks for errors by reading. Use after a job of several files or many steps; give it the request and the result.",
    "tester": "Runs a finished result and uses it the way a person would. Use after making or repairing a program, page, document or setting; give it the request and the path.",
    "council": "Looks at a working result as a USER, a PROFESSIONAL or a SKEPTIC and proposes what to keep, improve, remove or add. Use for large work, after the errors are corrected; name the role in the first line.",
}

LIGHT = ("checker", "tester")  # reading and running need no expensive model


def js(d):
    return json.dumps(d, ensure_ascii=False, indent=2) + "\n"


def agent(name, head, root):
    """head: the lines this program understands; root: how the text names the folder of the plugin."""
    body = (ROOT / f"agents/{name}.md").read_text(encoding="utf-8").split("---\n", 2)[2]
    body = body.replace("${CLAUDE_PLUGIN_ROOT}", root).replace("with Read once", "once")
    return f"---\nname: taskoutfit-{name}\ndescription: {AGENTS[name]}\n" + "".join(f"{x}\n" for x in head) + "---\n" + body


def agents(folder, end, head=lambda name: []):
    return {f"{folder}/taskoutfit-{n}{end}": agent(n, head(n), "<the folder of the taskoutfit plugin>") for n in AGENTS}


def common():
    """What every program gets: skills, rules, the script and what it reads."""
    out = {f"skills/{name}/{path}": body for name, files in connect.portable().items() for path, body in files.items()}
    out = {k: re.sub(r"taskoutfit:(checker|tester|council)", r"taskoutfit-\1", v) for k, v in out.items()}
    out["skills/taskoutfit/SKILL.md"] = (ROOT / "prompts/plugin-setup.md").read_text(encoding="utf-8")
    for name in ("fields.json", "professions.json"):
        out[f"skills/professional-rules/references/{name}"] = (fields.HERE / name).read_text(encoding="utf-8")
    out.update({f"scripts/{s}": (ROOT / "scripts" / s).read_text(encoding="utf-8") for s in SCRIPTS})
    out["prompts/rules.md"] = (ROOT / "prompts/rules.md").read_text(encoding="utf-8")
    out["LICENSE"] = (ROOT / "LICENSE").read_text(encoding="utf-8")
    return out


def run(program, event, root):
    return f'python3 "{root}/scripts/elsewhere.py" {program} {event}'


def claude_style(program, root, before, after="", names=("SessionStart", "UserPromptSubmit", "Stop", "PreToolUse", "PostToolUse"), unit=1):
    """before, after: the tools whose calls are looked at."""
    one = lambda e, seconds, tools="": [{**({"matcher": tools} if tools else {}), "hooks": [{"type": "command", "command": run(program, e, root), "timeout": seconds * unit}]}]
    return {"hooks": {**{n: one(e, 15) for n, e in zip(names, ("start", "prompt", "stop"))}, names[3]: one("before", 10, before), **({names[4]: one("after", 10, after)} if after else {})}}


def plugin():
    """plugin/: one folder for the programs whose manifest can name the files it uses."""
    readme = f"""# taskoutfit, the plugin for other programs

Made by `scripts/build.py` from the main repository; changes are made there. Installation and what works in which program: {REPO}#other-programs
"""
    codex = {**ABOUT, "homepage": REPO, "repository": REPO, "skills": "./skills/", "hooks": "./hooks/codex.json",
             "interface": {"displayName": "taskoutfit", "shortDescription": "Professional rules and a check before the work is reported as complete", "longDescription": MAIN["description"],
                           "developerName": "taskoutfit contributors", "category": "Productivity", "capabilities": ["Read", "Write"], "websiteURL": REPO}}
    copilot_hooks = {"version": 1, "hooks": {n: [{"type": "command", "bash": run("copilot", e, "${COPILOT_PLUGIN_ROOT:-$CLAUDE_PLUGIN_ROOT}"), "timeoutSec": 15}]
                                             for n, e in (("sessionStart", "start"), ("userPromptTransformed", "prompt"), ("agentStop", "stop"), ("preToolUse", "before"), ("postToolUse", "after"))}}
    copilot_hooks["hooks"]["preToolUse"][0]["bash"] += " || true"  # Copilot refuses the tool when this hook fails
    cursor_hooks = {"version": 1, "hooks": {n: [{"command": run("cursor", e, "${CURSOR_PLUGIN_ROOT}"), "timeout": 15, **({"loop_limit": 1} if e == "stop" else {})}]
                                            for n, e in (("sessionStart", "start"), ("beforeSubmitPrompt", "prompt"), ("afterAgentResponse", "answer"), ("stop", "stop"),
                                                         ("beforeShellExecution", "before"), ("preToolUse", "before"))}}
    cursor_hooks["hooks"]["preToolUse"][0]["matcher"] = "Write"
    return {
        **common(), "README.md": readme,
        ".codex-plugin/plugin.json": js(codex), "hooks/codex.json": js(claude_style("codex", "${PLUGIN_ROOT}", "Bash|apply_patch|Edit|Write", "Bash")),
        ".github/plugin/plugin.json": js({**ABOUT, "repository": REPO, "skills": "skills/", "agents": "agents/copilot/", "hooks": "hooks/copilot.json"}),
        "hooks/copilot.json": js(copilot_hooks), **agents("agents/copilot", ".agent.md"),
        ".cursor-plugin/plugin.json": js({**ABOUT, "repository": REPO, "skills": "./skills/", "agents": "./agents/cursor/", "hooks": "./hooks/cursor.json"}),
        "hooks/cursor.json": js(cursor_hooks), **agents("agents/cursor", ".md"),
        ".factory-plugin/plugin.json": js({**ABOUT, "repository": REPO, "hooks": "./hooks/droid.json"}),
        "hooks/droid.json": js(claude_style("droid", "${DROID_PLUGIN_ROOT}", "Execute|Edit|Create|ApplyPatch")), **agents("droids", ".md", lambda n: ["model: inherit"]),
        "package.json": js({"name": "taskoutfit", "version": MAIN["version"], "description": MAIN["description"], "license": "MIT", "type": "module", "main": "./opencode.js", "exports": {".": "./opencode.js"}}),
        "opencode.js": (ROOT / "packaging/opencode.js").read_text(encoding="utf-8"), **agents("agents/opencode", ".md"),
    }


def markets():
    """The files by which a program finds the plugin in this repository."""
    entry = {"name": "taskoutfit", "source": "./plugin", "description": SHORT}
    market = {"name": "taskoutfit", "owner": MAIN["author"], "plugins": [entry]}
    return {
        ".agents/plugins/marketplace.json": js({"name": "taskoutfit", "interface": {"displayName": "taskoutfit"}, "plugins": [
            {"name": "taskoutfit", "source": {"source": "local", "path": "./plugin"}, "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": "Productivity"}]}),
        ".github/plugin/marketplace.json": js({**market, "plugins": [{**entry, "version": MAIN["version"]}]}),
        ".cursor-plugin/marketplace.json": js(market),
        ".factory-plugin/marketplace.json": js(market),
    }


LANGUAGES = {"en": "English", "uk": "Українська", "ru": "Русский", "zh": "简体中文", "es": "Español", "pt": "Português (Brasil)", "fr": "Français",
             "de": "Deutsch", "ja": "日本語", "ko": "한국어", "hi": "हिन्दी", "it": "Italiano"}
ROW = re.compile(r'<p align="center" id="languages">.*?</p>', re.S)


def switcher(here, up=""):
    """The row of languages at the top of every page; here: the language of the page, up: the way to the root of the repository."""
    page = lambda code: up + {"en": "README.md", "ru": "README.ru.md"}.get(code, f"docs/i18n/{code}.md")
    return '<p align="center" id="languages">\n' + " · ".join(f"<b>{name}</b>" if code == here else f'<a href="{page(code)}">{name}</a>' for code, name in LANGUAGES.items()) + "\n</p>"


def strings(code):
    lines = (ROOT / f"packaging/i18n/{code}.txt").read_text(encoding="utf-8").splitlines()
    return dict(line.split(" = ", 1) for line in lines if line.strip())


def pages():
    """The page of the project in other languages: one layout, so that commands and tables are the same everywhere. README.md and README.ru.md are written by hand and get only the row."""
    layout = (ROOT / "packaging/i18n/page.md").read_text(encoding="utf-8")
    out = {}
    for code in LANGUAGES:
        if code in ("en", "ru"):
            name = "README.md" if code == "en" else "README.ru.md"
            row = switcher(code)
            out[name] = ROW.sub(lambda _: row, (ROOT / name).read_text(encoding="utf-8"), count=1)
            continue
        words = strings(code)
        body = re.sub(r"\{(\w+)\}", lambda m: switcher(code, "../../") if m[1] == "languages" else words[m[1]], layout)
        out[f"docs/i18n/{code}.md"] = f"<!-- Made by scripts/build.py from packaging/i18n/{code}.txt: edit that file -->\n" + body
    return out


def directory():
    """The Claude Code plugin without the packages for other programs, tests and pictures."""
    out = {}
    for folder in ("agents", "fields", "hooks", "prompts", "scripts", "skills", "tools"):
        for f in sorted((ROOT / folder).rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.name not in (".DS_Store", "build.py", "elsewhere.py"):
                out[f.relative_to(ROOT).as_posix()] = f.read_text(encoding="utf-8")
    about = {**MAIN, "homepage": REPO, "repository": REPO, "documentationUrl": f"{REPO}#readme", "supportUrl": f"{REPO}/issues", "privacyPolicyUrl": f"{REPO}/blob/main/SECURITY.md"}
    out[".claude-plugin/plugin.json"] = js(about)
    for name in ("LICENSE", "SECURITY.md", "install.py"):
        out[name] = (ROOT / name).read_text(encoding="utf-8").replace("](docs/", f"]({REPO}/blob/main/docs/")
    out["README.md"] = (ROOT / "packaging/directory.md").read_text(encoding="utf-8")
    return out


def branch(name):
    """An extension whose files lie at the root."""
    if name == "directory":
        return directory()
    title, install = {"gemini": ("Gemini CLI", f"gemini extensions install {REPO} --ref gemini"),
                      "qwen": ("Qwen Code", f"git clone -b qwen {REPO} taskoutfit-qwen\nqwen extensions install ./taskoutfit-qwen"),
                      "antigravity": ("Google Antigravity", f"git clone -b antigravity {REPO} taskoutfit-antigravity\nagy plugin install ./taskoutfit-antigravity")}[name]
    out = {**common(), "README.md": f"# taskoutfit for {title}\n\n```bash\n{install}\n```\n\nThis branch is made by `scripts/build.py` from the [main repository]({REPO}), which has the documentation and the source.\n"}
    if name == "gemini":
        out["gemini-extension.json"] = js({k: ABOUT[k] for k in ("name", "version", "description")})
        hooks = claude_style("gemini", "${extensionPath}", "run_shell_command|write_file|replace", "run_shell_command", ("SessionStart", "BeforeAgent", "AfterAgent", "BeforeTool", "AfterTool"), 1000)
        hooks["hooks"]["BeforeModel"] = [{"hooks": [{"type": "command", "command": run("gemini", "model", "${extensionPath}"), "timeout": 5000}]}]
        out["hooks/hooks.json"] = js(hooks)
        out.update(agents("agents", ".md", lambda n: ["kind: local", "max_turns: 20"] + ["model: flash"] * (n in LIGHT)))
    elif name == "qwen":
        out[".qoder-plugin/plugin.json"] = js({**ABOUT, "repository": REPO})
        out["hooks/hooks.json"] = js(claude_style("qwen", "${QODER_PLUGIN_ROOT}", "run_shell_command|write_file|edit", "run_shell_command"))
        out.update(agents("agents", ".md", lambda n: ["model: fast"] * (n in LIGHT)))
    else:
        out[".antigravity-plugin/plugin.json"] = js({**ABOUT, "repository": REPO})
        one = lambda e, seconds: {"type": "command", "command": f"python3 ./scripts/elsewhere.py antigravity {e}", "timeout": seconds}
        hooks = {n: [one(e, 15)] for n, e in (("SessionStart", "start"), ("PreInvocation", "prompt"), ("Stop", "stop"))}
        hooks["PreToolUse"] = [{"matcher": "run_command|write_file|edit_file", "hooks": [one("before", 10)]}]
        hooks["PostToolUse"] = [{"matcher": "run_command", "hooks": [one("after", 10)]}]
        out["hooks.json"] = js({"taskoutfit": hooks})
        out.update(agents("agents", ".md", lambda n: ["mainAgent: false", "subagent: true"] + ["model: flash"] * (n in LIGHT)))
    return out


def lay(root, files):
    for path, body in files.items():
        home.write(root / path, body)


def stale():
    want = {**{f"plugin/{k}": v for k, v in plugin().items()}, **markets(), **pages()}
    have = {f.relative_to(ROOT).as_posix() for f in (ROOT / "plugin").rglob("*") if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store"}
    return sorted([k for k, v in want.items() if not (ROOT / k).is_file() or (ROOT / k).read_text(encoding="utf-8") != v] + list(have - set(want)))


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        old = stale()
        sys.exit("Out of date, run scripts/build.py: " + ", ".join(old[:8]) if old else 0)
    if len(sys.argv) == 4 and sys.argv[1] == "--branch" and sys.argv[2] in ("gemini", "qwen", "antigravity", "directory"):
        target = Path(sys.argv[3])
        if target.exists() and any(target.iterdir()):
            sys.exit(f"{target} is not empty")
        lay(target, branch(sys.argv[2]))
    elif len(sys.argv) == 1:
        shutil.rmtree(ROOT / "plugin", ignore_errors=True)
        lay(ROOT / "plugin", plugin())
        lay(ROOT, {**markets(), **pages()})
    else:
        sys.exit(__doc__)
