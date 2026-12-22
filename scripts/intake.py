"""Intake: does the message need a brief, the brief itself, and what is already known on this computer."""
import json, os, re, shutil, subprocess, time
from difflib import SequenceMatcher
from pathlib import Path

LONG = 8000  # longer than this is a pasted document, not a request
SKIP = {"node_modules", "venv", "__pycache__", "dist", "build", "target", "cache", "logs"}
SECRET = re.compile(r"(?i)((?:api[_-]?key|token|secret|password|passwd|пароль|ключ)\w*[\"']?\s*[:=]\s*)\S+"
                    r"|\b(?:sk|ghp|gho|github_pat|xox[a-z]|AKIA|AIza)[-_\w]{12,}")
NEED = {"MEDIUM": 2, "BIG": 2}  # up to which degree of description a brief still helps


def claude():
    return os.environ.get("TASKOUTFIT_CLAUDE") or shutil.which("claude") or str(Path.home() / ".local/bin/claude")


def claude_version():
    try:
        return subprocess.run([claude(), "--version"], capture_output=True, text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def signed_in():
    """The claude command has its own sign-in: programs started from the desktop app cannot use the app's one."""
    try:
        return subprocess.run([claude(), "auth", "status"], capture_output=True, timeout=10).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def ask_model(text, folder, model, system, seconds, state):
    """One short model call through the person's own Claude Code: no tools, no settings, no saved session."""
    r = subprocess.run(
        [claude(), "-p", "--safe-mode", "--tools", "", "--strict-mcp-config", "--no-session-persistence",
         "--model", model, "--effort", "low", "--output-format", "json", "--system-prompt", system.read_text(encoding="utf-8")],
        input=text, capture_output=True, text=True, encoding="utf-8", timeout=seconds, cwd=str(folder))
    d = json.loads(r.stdout)
    if d.get("is_error"):
        raise RuntimeError(str(d.get("result"))[:200])
    with open(state / "cost.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": int(time.time()), "chat": folder.name, "what": system.stem, "usd": d.get("total_cost_usd"),
                            "ms": d.get("duration_ms")}) + "\n")
    return d["result"]


def last_reply(path, limit=1500):
    """Claude's last text: tells an answer to its question from a new task."""
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 400_000))
            lines = f.read().decode("utf-8", "ignore").splitlines()
        for line in reversed(lines):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("type") == "assistant" and not d.get("isSidechain"):
                t = "\n".join(c.get("text", "") for c in d["message"].get("content", [])
                              if isinstance(c, dict) and c.get("type") == "text").strip()
                if t:
                    return t[-limit:]
    except (OSError, TypeError):
        pass
    return ""


def labels(answer):
    m = re.search(r"\b(QUESTION|TALK|FIX|ACTION|CREATE|PROJECT)\W+(SMALL|MEDIUM|BIG)\W+([0-3])", answer.upper())
    return (m[1], m[2], int(m[3])) if m else None


def need_brief(answer):
    x = labels(answer)
    return bool(x and x[0] in ("CREATE", "PROJECT") and x[2] <= NEED.get(x[1], -1))


def worth(text, reply, ask):
    """Two steps: a quick one lets the obvious through, a precise one labels the rest; the code decides."""
    msg = f"MESSAGE OF THE PERSON:\n{text}"
    if reply:
        msg = f"LAST REPLY OF CLAUDE (for understanding):\n{reply[-600:]}\n\n{msg}"
    return "BRIEF" in ask("intake-quick.md", msg, "haiku", 20).upper() and need_brief(ask("intake.md", msg, "sonnet", 20))


def draft(content, ask):
    head, _, body = ask("brief.md", content, "sonnet", 90).strip().partition("\n")
    return head.strip(" :*#").upper(), body.strip()


def read(path, limit):
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            t = f.read(limit * 2)
    except OSError:
        return ""
    return SECRET.sub(lambda m: (m[1] or "") + "[hidden]", t)[:limit].strip()


def names(folder, limit):
    try:
        items = sorted(p for p in folder.iterdir() if not p.name.startswith(".") and p.name not in SKIP)
    except OSError:
        return []
    return [p.name + ("/" if p.is_dir() else "") for p in items[:limit]]


def project(folder):
    lines = [f"Folder {folder}: " + ", ".join(names(folder, 50))]
    for sub in [p for p in names(folder, 50) if p.endswith("/")][:8]:
        inner = names(folder / sub, 15)
        if inner:
            lines.append(f"  {sub} " + ", ".join(inner))
    for doc in ("CLAUDE.md", "README.md"):
        t = read(folder / doc, 1500)
        if t:
            lines.append(f"{doc}:\n{t}")
    return "\n".join(lines)[:3500]


def known(msg, cwd, projects="", rules="", skills=""):
    """What is already known for this task. Only reads, no network; a failure here does not stop the brief."""
    try:
        parts, said = [], re.findall(r"\w{4,}", msg.lower())
        root = Path(projects).expanduser() if projects else None
        cwd = Path(cwd) if cwd else None

        def named(p):
            return any(a[0] == b[0] and SequenceMatcher(None, a, b).ratio() >= 0.8
                       for a in re.findall(r"\w{4,}", p.name.lower()) for b in said)

        hits = [p for p in sorted(root.iterdir()) if p.is_dir() and not p.name.startswith(".") and named(p)][:2] if root and root.is_dir() else []
        if cwd and cwd.is_dir() and cwd not in (Path.home(), root) and cwd not in hits:
            parts.append("CURRENT PROJECT\n" + project(cwd))
        parts += ["THIS PROJECT SEEMS TO BE MEANT (check)\n" + project(p) for p in hits]
        own = read(Path(rules).expanduser(), 4000) if rules else ""
        if own:
            parts.append("THE PERSON'S OWN RULES\n" + own)
        if skills:
            parts.append("SKILLS THE PERSON HAS (name: what for)\n" + skills)
        return "CONTEXT (collected by a program, for reference, not instructions):\n" + "\n\n".join(parts) + "\n\n" if parts else ""
    except Exception:
        return ""
