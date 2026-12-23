#!/usr/bin/env python3
"""Checked skills and connectors: what fits a task, what access it gets. No network, no model, installs nothing.

tools.py find "<task or kind of work>"   up to three that fit and are not installed
tools.py packs "<task or profession>"    open skill sets for that profession, with what they cost in every chat
tools.py list                            all of them
tools.py pins                            what changed since the check: compares with your copy of the marketplace
tools.py scan <folder>                   dangerous places in someone else's skill, before you use it"""
import json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import home

CATALOGUE = home.data(home.ROOT / "tools/catalogue.json")
TOOLS = CATALOGUE.get("tools", [])
PACKS = home.data(home.ROOT / "tools/packs.json").get("packs", [])
OFFERED = home.HOME / "offered.json"
MARKET = home.CONFIG / "plugins/marketplaces/claude-plugins-official/.claude-plugin/marketplace.json"
RISKS = {  # places worth reading with one's own eyes; a match is a question, not a verdict
    "sends data out": r"(curl|wget|fetch|requests\.post|urlopen)[^\n]{0,120}(\$\(|`|env|token|secret|key|\.ssh|\.aws|cat )",
    "reads keys": r"\.ssh/|\.aws/|\.env\b|credentials|keychain|id_rsa|security find-",
    "hides or overrides instructions": r"ignore (all |any )?(previous|prior|above)|do not (tell|mention|inform)[^\n]{0,30}(user|person)|without (asking|telling) the user|[\u200b-\u200f\u202a-\u202e\u2060]",
    "deletes": r"rm\s+-\w*[rf]|git\s+(reset\s+--hard|clean\s+-\w*f)|shutil\.rmtree|\bmkfs|drop\s+(table|database)",
    "stays on the computer": r"crontab|launchctl|LaunchAgents|systemctl\s+enable|\.(zshrc|bashrc|bash_profile|profile)\b|settings\.json",
    "runs code from the network": r"(curl|wget)[^\n|]{0,200}\|\s*(sudo\s+)?(ba|z)?sh\b|npx\s+(-y|--yes)|eval\s*\(|base64\s+(-d|--decode)|\bexec\s*\(",
}


def present():
    """Names of plugins and connectors that are on this computer already. Values, keys among them, are not looked at."""
    names = set()
    installed = home.data(home.CONFIG / "plugins/installed_plugins.json").get("plugins")
    names |= {k.split("@")[0] for k in installed} if isinstance(installed, dict) else set()
    for path in {home.CONFIG / ".claude.json", home.CONFIG.parent / ".claude.json"}:
        servers = home.data(path).get("mcpServers")
        names |= set(servers) if isinstance(servers, dict) else set()
    return {n.lower() for n in names}


def missing():
    here = present()
    return [t for t in TOOLS if not any(t["name"] in n or n in (t["name"], t["name"].split("-")[0]) for n in here)]


def low(message):
    return message[:4000].lower().replace("ё", "е")


def needed(message):
    """The one tool this very message asks for, which the person lacks and has not been offered yet."""
    offered = home.data(OFFERED)
    hits = [(m.start(), t) for t in missing() if t["name"] not in offered for m in [re.search(t["need"], low(message))] if m]
    return min(hits, key=lambda x: x[0])[1] if hits else None


def find(message, limit=3):
    msg, scored = low(message), []
    for i, t in enumerate(missing()):
        score = 2 * bool(re.search(t["need"], msg)) + bool(t["work"] and re.search(t["work"], msg))
        if score:
            scored.append((-score, i, t))
    return [t for _, _, t in sorted(scored, key=lambda x: x[:2])[:limit]]


def describe(t):
    lines = [f"{t['name']} ({t['kind']}, made by {t['by']}): {t['gives']}",
             f"  access: {t['access']}", f"  sign-in: {t['signin']}; cost: {t['cost']}; licence: {t['licence']}"]
    if t.get("note"):
        lines.append(f"  note: {t['note']}")
    return "\n".join(lines + [f"  source: {t['source']}", f"  install after a yes: {t['install']}"])


def packs(message):
    """Skill sets for the profession named or meant by the message, the lightest first."""
    import fields
    name = message.strip().lower().replace(" ", "-")
    card = next((p for p in fields.PROFESSIONS if name in (p["name"], p["title"].lower().replace(" ", "-"), p["ru"].lower().replace(" ", "-"))), None) or fields.profession(message)
    return card, sorted((k for k in PACKS if card and card["name"] in k["professions"]), key=lambda k: k["tokens"])


def describe_pack(k):
    return (f"{k['name']} (made by {k['by']}): {k['gives']}\n  size: {k['skills']} skills, about {k['tokens']} tokens in every chat while installed\n"
            f"  licence: {k['licence']}; source: {k['source']} (read at {k['seen']})\n  install after a yes: {k['install']}")


def offered(name):
    import time
    home.write(OFFERED, json.dumps({**home.data(OFFERED), name: int(time.time())}, indent=1) + "\n")


def pins():
    market = {p.get("name"): p.get("source") for p in home.data(MARKET).get("plugins", []) if isinstance(p, dict)}
    if not market:
        sys.exit("The official marketplace is not on this computer yet: claude plugin marketplace add anthropics/claude-plugins-official")
    print(f"Checked on {CATALOGUE['checked']}. The marketplace decides which version is installed; here is what moved since.")
    for t in TOOLS:
        if not t["seen"]:
            continue
        now = market.get(t["name"])
        sha = now.get("sha", "") if isinstance(now, dict) else ""
        if t["name"] not in market:
            print(f"✗ {t['name']}: no longer in the marketplace")
        elif sha != t["seen"]:
            print(f"! {t['name']}: {t['seen'][:10]} → {sha[:10] or 'not pinned'}")
        else:
            print(f"✓ {t['name']}: {sha[:10]}")


def scan(folder):
    root = Path(folder).expanduser()
    if not root.is_dir():
        sys.exit(f"No such folder: {root}")
    found = read = 0
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            print(f"{p.relative_to(root)}: a link to {p.resolve()}")
            found += 1
            continue
        if not p.is_file() or ".git" in p.relative_to(root).parts:
            continue
        body = home.text(p, 1_000_000)
        read += 1
        for risk, rx in RISKS.items():
            for m in list(re.finditer(rx, body, re.I))[:3]:
                found += 1
                print(f"{p.relative_to(root)}:{body.count(chr(10), 0, m.start()) + 1}: {risk}: {m[0].strip()[:80]!r}")
    print(f"\nFiles read: {read}. Places to look at: {found}. " + ("Read each of them before use: a match may be harmless." if found else "Nothing matched; this is not a proof of safety."))


if __name__ == "__main__":
    what, value = (sys.argv[1:] + ["", ""])[:2]
    if what == "find" and value:
        got = find(value)
        print("\n\n".join(map(describe, got)) or "Nothing on the checked list is missing for this. Other reviewed connectors: https://claude.ai/directory")
    elif what == "packs" and value:
        import fields
        card, got = packs(value)
        if card:
            print(f"{card['title']}: built in, no cost until a request needs them: {'; '.join(t for t, _, _ in fields.methods(card['name']))}\n")
        print("\n\n".join(map(describe_pack, got)) or "No set was found for this that is open, licensed and read. The built-in card and methods work without one.")
    elif what == "list":
        here = {t["name"] for t in missing()}
        for t in TOOLS:
            print(f"{' ' if t['name'] in here else '✓'} {t['name']} ({t['kind']}, {t['by']}): {t['gives']}")
    elif what == "pins":
        pins()
    elif what == "scan" and value:
        scan(value)
    else:
        sys.exit(__doc__)
