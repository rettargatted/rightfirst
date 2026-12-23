#!/usr/bin/env python3
"""Before and after a tool of the model runs: holds a command that would destroy work, keeps changes inside one folder if the person asked for it, shortens long output.
Called by Claude Code directly; the hooks of the other programs come through elsewhere.py."""
import json, os, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import commands

SHELL = {"Bash", "bash", "shell", "Shell", "Execute", "run_shell_command", "run_command", "powershell", "run_in_terminal"}
CHANGE = {"Edit", "Write", "MultiEdit", "NotebookEdit", "edit", "write", "create", "Create", "ApplyPatch", "apply_patch", "patch", "write_file", "edit_file", "replace", "multiedit",
          "create_file", "replace_string_in_file", "multi_replace_string_in_file", "insert_edit_into_file"}
ASK = "This command {0}. taskoutfit holds it until you agree."
WAIT = ("taskoutfit holds this command: it {0}. Do not run it another way. If the task does not need it, choose a way that loses nothing. "
        "If it does, tell the person exactly what will be lost and ask. After their yes the same command goes through.")
OUTSIDE = "The person limited changes to {0}, and {1} is outside it. Do the work inside that folder, or say what has to change elsewhere and why. The person lifts the limit with: taskoutfit only off"


def lock_file(folder, sid):
    return Path(folder) / "only" / re.sub(r"[^\w-]", "", sid)[:80]


def limit(folder, sid, where, cwd):
    """The person's words "taskoutfit only <folder>": keep changes there in this chat. Returns the answer for the person."""
    file = lock_file(folder, sid)
    if re.fullmatch(r"(?:off|nothing|выкл\w*|снять|отмен\w*)", where, re.I):
        file.unlink(missing_ok=True)
        return "Changes are allowed in all folders again."
    path = Path(os.path.realpath(Path(cwd or os.getcwd()) / Path(where.strip("\"'`«»")).expanduser()))
    if not path.is_dir():
        return f"There is no folder {path}. Nothing was limited."
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(str(path), encoding="utf-8")
    return f"In this chat files are changed only in {path}. This covers the editing tools; commands in the terminal are not limited by it. To lift it: taskoutfit only off"


def before(folder, sid, tool, args, cwd):
    """What stands in the way of a tool: ("ask", what the command destroys, the command), ("deny", why, "") or None."""
    import home
    if tool in SHELL:
        line = str(args.get("command") or args.get("CommandLine") or args.get("cmd") or "")
        where = args.get("dir_path") or args.get("workdir") or args.get("working_directory") or args.get("Cwd") or ""
        why = commands.danger(line, os.path.join(cwd or os.getcwd(), str(where)))
        return ("ask", why, line) if why and home.has("guard") else None
    file = lock_file(folder, sid)
    if tool not in CHANGE or not file.exists():
        return None
    only = file.read_text(encoding="utf-8")
    patch = str(args.get("command") or args.get("patch") or args.get("patchText") or args.get("input") or "")
    paths = re.findall(r"^\*\*\* (?:(?:Add|Update|Delete) File|Move to): (.+)$", patch, re.M)
    paths += [str(args[k]) for k in ("file_path", "filePath", "path", "Path", "notebook_path") if args.get(k)]
    paths += [str(r["filePath"]) for r in args.get("replacements") or [] if isinstance(r, dict) and r.get("filePath")]
    for p in paths:
        full = os.path.realpath(os.path.join(cwd or os.getcwd(), os.path.expanduser(p.strip())))
        if full != only and not full.startswith(only.rstrip("/") + "/"):
            return "deny", OUTSIDE.format(only, full), ""
    return None


def after(tool, args, output):
    """A shorter output, or ""."""
    if tool not in SHELL or not isinstance(output, str) or len(output) < 3000:
        return ""
    import home
    return commands.shorten(str(args.get("command") or args.get("CommandLine") or ""), output) if home.has("output") else ""


def main():
    d = json.load(sys.stdin)
    state = Path(os.environ.get("TASKOUTFIT_STATE") or os.environ.get("CLAUDE_PLUGIN_DATA") or Path(__file__).resolve().parent.parent / "state")
    if os.environ.get("CLAUDE_CODE_ENTRYPOINT") == "sdk-cli" and not os.environ.get("TASKOUTFIT_TEST") or (state / "off").exists():
        return None
    sid, args = re.sub(r"[^\w-]", "", d.get("session_id") or ""), d.get("tool_input") or {}
    event = d["hook_event_name"]
    if event == "PreToolUse":
        found = before(state, sid, d["tool_name"], args, d.get("cwd"))
        more = found and {"permissionDecision": found[0], "permissionDecisionReason": ASK.format(found[1]) if found[0] == "ask" else found[1]}
    else:
        result = d.get("tool_response")
        short = after(d["tool_name"], args, result.get("stdout")) if isinstance(result, dict) else ""
        more = short and {"updatedToolOutput": {**result, "stdout": short}}
    if not more:
        return None
    chat = state / "chats" / sid / "state.json"  # read only now: most commands end above
    if chat.exists() and json.loads(chat.read_text(encoding="utf-8")).get("off"):
        return None
    return {"hookSpecificOutput": {"hookEventName": event, **more}}


if __name__ == "__main__":
    try:
        answer = main()
        if answer:
            print(json.dumps(answer, ensure_ascii=False))
    except Exception as e:  # a failure here never stops the work
        print(f"taskoutfit did not check this command: {type(e).__name__}: {str(e)[:100]}", file=sys.stderr)
