"""Ready settings files for a company. Writes only into a new folder: an administrator reads them and puts them in place."""
import json, re, subprocess
from pathlib import Path

import connect, home

REPO = "rettargatted/taskoutfit"


def version():
    return home.data(home.ROOT / ".claude-plugin/plugin.json")["version"]


def commit():
    """The exact commit of this copy, or nothing."""
    try:
        got = subprocess.run(["git", "-C", str(home.ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=10).stdout.strip() if (home.ROOT / ".git").exists() else ""
    except (OSError, subprocess.TimeoutExpired):
        got = ""
    if not got:
        rows = (home.data(home.CONFIG / "plugins/installed_plugins.json").get("plugins") or {}).get("taskoutfit@taskoutfit") or []
        got = next((r.get("gitCommitSha") or "" for r in rows if isinstance(r, dict)), "")
    return got if re.fullmatch(r"[0-9a-f]{40}", got) else ""


def make(folder, pace, off, pin):
    if folder.exists() and any(folder.iterdir()):
        raise connect.Stop(f"{folder} is not empty")
    parts = [home.part_named(x) or x for x in off]
    wrong = [p for p in parts if p not in home.PARTS]
    if wrong:
        raise connect.Stop(f"Unknown part: {', '.join(wrong)}. Parts: {', '.join(home.PARTS)}")
    ref = commit() if pin == "commit" else f"v{version()}" if pin == "version" else pin
    if not ref:
        raise connect.Stop("The commit of this copy is unknown; use --pin version")
    market = {"taskoutfit": {"source": {"source": "github", "repo": REPO, "ref": ref}, "autoUpdate": False}}
    on = {"taskoutfit@taskoutfit": True}
    options = {k: v for k, v in home.PACES.get(pace or "balanced", {}).items()}
    if parts:
        options["parts_off"] = ", ".join(parts)
    managed = {"extraKnownMarketplaces": market, "enabledPlugins": on, **({"pluginConfigs": {"taskoutfit@taskoutfit": {"options": options}}} if options else {})}
    dump = lambda d: json.dumps(d, indent=2, ensure_ascii=False) + "\n"
    home.write(folder / "repository/.claude/settings.json", dump({"extraKnownMarketplaces": market, "enabledPlugins": on}))
    home.write(folder / "company/50-taskoutfit.json", dump(managed))
    need = "Claude Code 2.1.324 or newer on every computer" if re.fullmatch(r"[0-9a-f]{40}", ref) else "Claude Code 2.1.292 or newer on every computer"
    home.write(folder / "READ-ME-FIRST.md", f"""# taskoutfit for a team

Pinned to `{ref}` (version {version()}). It changes only when you change this value. Needs {need}.

**One repository.** Merge `repository/.claude/settings.json` into the file of the same name in the repository. Each person then runs once:

    claude plugin install taskoutfit@taskoutfit --scope project

**Every computer.** `company/50-taskoutfit.json` is a managed settings file: deliver it the way you deliver the other managed settings of Claude Code. People cannot switch it off. Merge it by hand if your marketplaces are limited by `strictKnownMarketplaces`: that list must allow `{REPO}` with this same `ref`.

**Other AI programs.** `python3 {home.ROOT}/scripts/setup.py connect --project <repository>` adds the same rules and skills to `AGENTS.md` and `.agents/skills`, with nothing personal in them. Commit them like any other file.

What it reads, writes and sends: https://github.com/{REPO}/blob/main/SECURITY.md
""")
    return f"{folder}: settings for one repository, for the whole company, and READ-ME-FIRST.md. Pinned to {ref}. Nothing was installed or changed."
