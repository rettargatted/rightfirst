#!/usr/bin/env python3
"""usage.py [days]: what Claude Code used on this computer, by day and by model, from its own records. Nothing is sent anywhere.
The dollars are calculated from the public API prices; a subscription is not billed by them."""
import calendar, json, re, sys, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import home

READ = "2026-12-23"  # when the prices were read at platform.claude.com/docs/en/about-claude/pricing
PRICES = {  # dollars for a million tokens: input, written to the cache for 5 minutes, for an hour, read from the cache, output
    "fable 5.2": (8, 10, 16, .20, 40), "fable 5.1": (10, 12.5, 20, .25, 50), "fable 5": (10, 12.5, 20, 1, 50),
    "opus 5.6": (4, 5, 8, .20, 20), "opus 5.5": (4, 5, 8, .20, 20), "opus 5": (5, 6.25, 10, .50, 25),
    "opus 4.8": (5, 6.25, 10, .50, 25), "opus 4.7": (5, 6.25, 10, .50, 25), "opus 4.6": (5, 6.25, 10, .50, 25), "opus 4.5": (5, 6.25, 10, .50, 25),
    "opus 4.1": (15, 18.75, 30, 1.5, 75), "opus 4": (15, 18.75, 30, 1.5, 75),
    "sonnet 5.6": (2, 2.5, 4, .10, 10), "sonnet 5.5": (2, 2.5, 4, .10, 10), "sonnet 5": (2, 2.5, 4, .20, 10),
    "sonnet 4.6": (3, 3.75, 6, .30, 15), "sonnet 4.5": (3, 3.75, 6, .30, 15), "sonnet 4": (3, 3.75, 6, .30, 15),
    "haiku 5.5": (.10, .125, .20, .01, .50), "haiku 5.5 long": (.50, .625, 1, .05, 2.50), "haiku 4.5": (1, 1.25, 2, .10, 5),
}
LONG = 100_000  # above this size of a request haiku 5.5 has the higher price
OTHERS = "Other programs keep their records in other formats; ccusage reads most of them: https://github.com/ryoppippi/ccusage"


def model(name):
    m = re.search(r"(fable|opus|sonnet|haiku)-(\d+)(?:-(\d)(?!\d))?", name or "")
    return m and f"{m[1]} {m[2]}" + (f".{m[3]}" if m[3] else "")


def requests(since):
    """Each request once: a record is repeated for every part of an answer, the last one has the full count."""
    found = {}
    for f in (home.CONFIG / "projects").rglob("*.jsonl"):
        try:
            if f.stat().st_mtime < since:
                continue
            with open(f, "rb") as lines:
                for line in lines:
                    if b'"usage"' not in line or b'"assistant"' not in line:
                        continue
                    try:
                        d = json.loads(line)
                        m = d["message"]
                        t = calendar.timegm(time.strptime(d["timestamp"][:19], "%Y-%m-%dT%H:%M:%S"))
                        if t >= since and model(m.get("model")) and isinstance(m.get("usage"), dict):
                            found[m.get("id"), d.get("requestId")] = (t, model(m["model"]), m["usage"])
                    except (ValueError, KeyError, TypeError):
                        continue
        except OSError:
            continue
    return found.values()


def count(u):
    n = lambda d, k: d.get(k) if isinstance(d.get(k), (int, float)) else 0
    made = u.get("cache_creation") if isinstance(u.get("cache_creation"), dict) else {}
    hour = n(made, "ephemeral_1h_input_tokens")
    return n(u, "input_tokens"), max(0, n(u, "cache_creation_input_tokens") - hour), hour, n(u, "cache_read_input_tokens"), n(u, "output_tokens")


def cost(name, tokens, u):
    if name == "haiku 5.5" and sum(tokens[:4]) > LONG:
        name += " long"
    if name not in PRICES:
        return None
    return sum(t * p for t, p in zip(tokens, PRICES[name])) / 1e6 * (2 if u.get("speed") == "fast" else 1)


def short(n):
    return f"{n / 1e6:.1f}M" if n >= 1e6 else f"{n / 1e3:.0f}k" if n >= 1000 else str(int(n))


def report(days=7):
    days = max(1, min(int(days), 90))
    midnight = time.mktime((*time.localtime()[:3], 0, 0, 0, 0, 0, -1))
    by_model, by_day, unknown = {}, {}, set()
    for t, name, u in requests(midnight - (days - 1) * 86400):
        tokens = count(u)
        c = cost(name, tokens, u)
        if c is None:
            unknown.add(name)
        for table, key in ((by_model, name), (by_day, time.strftime("%Y-%m-%d", time.localtime(t)))):
            row = table.setdefault(key, [0, 0, 0, 0, 0, 0.0])
            for i, x in enumerate((1, tokens[0], tokens[1] + tokens[2], tokens[3], tokens[4], c or 0)):
                row[i] += x
    if not by_model:
        return f"Claude Code has no records on this computer for the last {days} days. {OTHERS}"
    line = lambda k, r: f"{k:<11}{r[0]:>9}{short(r[1]):>9}{short(r[2]):>12}{short(r[3]):>12}{short(r[4]):>9}{r[5]:>10.2f}"
    top = f"{'':<11}{'requests':>9}{'input':>9}{'cache write':>12}{'cache read':>12}{'output':>9}{'$':>10}"
    total = [sum(r[i] for r in by_model.values()) for i in range(6)]
    out = [f"Claude Code on this computer, last {days} days", "", top] + [line(k, r) for k, r in sorted(by_model.items(), key=lambda x: -x[1][5])] + [line("total", total), "", top]
    out += [line(k, r) for k, r in sorted(by_day.items(), reverse=True)]
    out += ["", f"The dollars are calculated from the public API prices read on {READ}. A subscription is not billed by them; they show what weighs most."]
    if unknown:
        out.append("Without a known price, counted as 0: " + ", ".join(sorted(unknown)) + ".")
    return "\n".join(out + [OTHERS])


if __name__ == "__main__":
    print(report(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].isdigit() else 7))
