"""Shell commands of the model: danger() names what a command would destroy, shorten() leaves out the noise of a long output.

danger() reads the command the way a shell does: only what is really run counts, so a text in echo, grep or a commit message holds nothing.
It is a seat belt and no lock: a script that deletes files by itself, or a command built to get around it, is not recognised.
Everything here is local: no network, no model."""
import os, re, shlex, subprocess, tempfile, time
from pathlib import Path

# Deleting

MADE = {"node_modules", "dist", "build", "out", "target", ".next", ".nuxt", ".output", ".svelte-kit", ".turbo", ".cache", ".parcel-cache", ".vite", "coverage", ".nyc_output",
        "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".tox", ".venv", "venv", ".gradle", "DerivedData", "Pods", "tmp", "temp", ".tmp", ".eggs", ".build", "Caches"}  # programs make these again
KEYWORDS = {"do", "then", "else", "elif", "if", "while", "until", "{", "}", "!", "time", "nohup", "command", "builtin", "exec", "doas", "stdbuf", "setsid"}
WITH_VALUE = {"sudo": "ugpCDhRTU", "env": "uSC", "nice": "n", "timeout": "ks", "xargs": "IInPLsdEa", "ionice": "cnp"}
SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "fish"}
TEMP = {os.path.realpath(p) for p in ("/tmp", "/var/tmp", "/var/folders", tempfile.gettempdir())}
SOME = "\0"  # a variable that is set to something unknown
DATABASES = {"psql", "mysql", "mariadb", "sqlite3", "sqlcmd", "mongosh", "mongo", "duckdb", "clickhouse-client", "bq", "snowsql", "cockroach", "usql", "pgcli", "mycli", "litecli"}
SQL = re.compile(r"\bdrop\s+(table|database|schema|collection|keyspace)\b|\btruncate\s+(table\s+)?[\w\"`.]+|\bdropDatabase\s*\(|\.drop\s*\(\s*\)|deleteMany\s*\(\s*(\{\s*\})?\s*\)", re.I)
DELETE = re.compile(r"\bdelete\s+from\s+[^;]*", re.I)
TOOLS = [(re.compile(p, re.I), why) for p, why in (
    (r"^(\S+ )*prisma (migrate reset|db push .*--force-reset)|^(\S+ )*(rails|rake) .*\bdb:(drop|reset|schema:load)|\bartisan (migrate:(fresh|reset)|db:wipe)|manage\.py (flush|reset_db)|"
     r"^(\S+ )*sequelize(-cli)? db:drop|^(\S+ )*typeorm schema:drop|^(\S+ )*supabase db reset|\bdoctrine:(schema|database):drop|^mix ecto\.(drop|reset)|^diesel database reset|^dropdb\b", "erases the data of a database"),
    (r"^redis-cli .*\bflush(all|db)\b", "erases all keys of a Redis database"),
    (r"^(terraform|tofu|terragrunt) (\S+ )*(destroy|apply .*-destroy)\b|^pulumi destroy|^(\S+ )*cdk destroy|^(\S+ )*(sls|serverless) remove|^sam delete", "destroys running infrastructure"),
    (r"^(kubectl|oc) (?!.*--dry-run)(\S+ )*delete\b|^helm (\S+ )*(uninstall|delete)\b", "deletes resources of a cluster"),
    (r"^(docker|podman) (volume (rm|prune)|system prune .*--volumes)|^(docker|podman)(-| )compose (.* )?down\b.* (-v|--volumes)\b", "deletes volumes with their data"),
    (r"^aws (\S+ )*s3 (rm .*--recursive|rb\b|sync .*--delete)|^aws (\S+ )*(delete-|terminate-)\S+|^gsutil (\S+ )*rm\b.* -r|^gsutil (\S+ )*rm -\w*r|^gcloud .*\bdelete\b|^az .*\bdelete\b", "deletes data or resources in a cloud"),
    (r"^gh (repo|release|secret|variable|gist) delete|^(npm|pnpm|yarn npm|yarn) unpublish|^(\S+ )*(vercel|netlify) (rm|remove|sites:delete)\b|^heroku (apps:destroy|pg:reset)|^(fly|flyctl) (apps|volumes|machine) destroy|^supabase projects delete|"
     r"^firebase (firestore:delete|projects:delete)", "deletes something that is published or in use"),
    (r"^(mkfs|newfs|wipefs)|^dd .*\bof=/dev/(?!null)|^diskutil (erase|zero|random|secureErase|partitionDisk|apfs delete)", "erases a disk"),
    (r"^crontab -r\b", "deletes all scheduled commands of this user"),
    (r"^shred\b", "erases files beyond recovery"),
)]


def bare(command):
    """The command without the bodies of here-documents, and those bodies with the line that reads them."""
    lines, kept, bodies = command.split("\n"), [], []
    while lines:
        line = lines.pop(0)
        kept.append(line)
        for _, end in re.findall(r"(?<!<)<<-?\s*(['\"]?)([\w.-]+)\1", line):
            body = []
            while lines and lines[0].strip() != end:
                body.append(lines.pop(0))
            lines[:1] = []
            bodies.append((line, "\n".join(body)))
    return "\n".join(kept), bodies


def words(command):
    """The simple commands of a line, each as a list of words with the sign that stands before it."""
    def read(text):
        x = shlex.shlex(text, posix=True, punctuation_chars=";&|()<>\n")
        x.whitespace, x.commenters, x.whitespace_split = " \t\r", "", True
        return list(x)
    command = command.replace("\\\n", " ")
    try:
        tokens = read(command)
    except ValueError:  # an apostrophe in a comment
        try:
            tokens = read(re.sub(r"(?m)(^|\s)#.*$", "", command))
        except ValueError:
            tokens = re.findall(r"[;&|\n()]+|[^\s;&|()]+", command)
    out, now, sign, skip = [], [], "", False
    for t in tokens:
        if t and not t.strip(";&|()<>\n"):
            if "<" in t or ">" in t:
                skip = True  # the next word is a file or a number of a stream
                if now and now[-1].isdigit():
                    now.pop()  # 2>&1
                continue
            if now:
                out.append((sign, now))
            now, sign, skip = [], t, False
        elif skip:
            skip = False
        elif t.startswith("#") and not now:
            now = ["#"]
        else:
            now.append(t)
    return out + ([(sign, now)] if now else [])


def unwrap(w):
    """What is really run: without sudo, env, xargs, "do" and settings of variables. Says whether xargs gives the list."""
    listed, w = False, list(w)
    while w:
        name = os.path.basename(w[0])
        if name in KEYWORDS or re.match(r"[A-Za-z_]\w*\+?=", w[0]):
            w = w[1:]
        elif name in WITH_VALUE:
            listed, w = listed or name == "xargs", w[1:]
            while w and (w[0].startswith("-") or name == "env" and "=" in w[0]):
                w = w[2:] if len(w[0]) == 2 and w[0][1] in WITH_VALUE[name] else w[1:]
            if name == "timeout":
                w = w[1:]
        else:
            return [name] + w[1:], listed
    return [], listed


def git(cwd, *args):
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=3).stdout
    except (OSError, subprocess.SubprocessError):
        return ""


def unsaved(cwd, paths=()):
    """Changes to files under version control that no commit has."""
    return any(x[:2] != "??" for x in git(cwd, "status", "--porcelain", *(["--", *paths] if paths else [])).splitlines())


class Place:
    """Where a command runs, and what is known about its variables."""
    def __init__(self, cwd, remote=False):
        self.start = self.now = os.path.realpath(cwd or os.getcwd())
        self.remote, self.vars = remote, {}
        root = Path(self.start)
        self.project = str(next((p for p in (root, *root.parents) if (p / ".git").exists() and p != Path.home()), root))
        self.home = os.path.realpath(Path.home())
        self.temp = TEMP

    def learn(self, w):
        for x in w:
            m = re.match(r"([A-Za-z_]\w*)=(.*)", x, re.S)
            if not m:
                break
            value = self.fill(m[2])
            self.vars[m[1]] = SOME if "$" in value or "`" in value else value
        if w[0] in ("for", "select") and len(w) > 1:
            self.vars[w[1]] = SOME
        if "read" in w[:2]:
            self.vars.update({x: SOME for x in w if re.fullmatch(r"[A-Za-z_]\w*", x) and x not in ("while", "read")})

    def fill(self, word):
        return re.sub(r"\$\{(\w+)[^}]*\}|\$(\w+)", lambda m: self.vars.get(m[1] or m[2], os.environ.get(m[1] or m[2], "")), word)

    def path(self, word):
        """The full path a word stands for, up to the first pattern; an unknown variable is empty, as in a shell."""
        word = self.fill(word)
        if not word or SOME in word:
            return ""
        word = os.path.expanduser(word)
        parts = os.path.join(self.now, word).split("/")
        while len(parts) > 1 and re.search(r"[*?\[{]", parts[-1]) and re.fullmatch(r"[*.?!{},\[\]]+", parts[-1]):
            parts.pop()  # "folder/*" is the folder
        fixed = []
        for p in parts:
            if re.search(r"[*?\[{]", p):
                break
            fixed.append(p)
        full = os.path.normpath("/".join(fixed) or "/")
        full = os.path.join(os.path.realpath(os.path.dirname(full)), os.path.basename(full))  # a link itself is deleted, not what it leads to
        return full if len(fixed) == len(parts) else full + "/*"

    def within(self, path, folder):
        return path == folder or path.startswith(folder.rstrip("/") + "/")

    def loss(self, word):
        """Why deleting this path with everything in it is dangerous, or ""."""
        full = self.path(word)
        if not full:
            return ""
        some, full = full.endswith("/*"), full[:-2] if full.endswith("/*") else full
        name = os.path.basename(full)
        if self.within(self.home, full) or full.count("/") < 2 and full not in self.temp:
            return "" if some and self.within(full, self.project) else f"deletes {full}, a folder of the system or the whole home folder"
        if name == ".git" or "/.git/" in full + "/":
            return f"deletes the history of the project ({full})"
        if name in MADE or {"Caches", ".cache", "node_modules"} & set(full.split("/")) or any(self.within(full, t) and full != t for t in self.temp):
            return ""
        if not some and self.within(self.project, full) or full == self.start and not some:
            return f"deletes the whole project folder {full}"
        if self.remote:
            return f"deletes {full} on another computer"
        if not os.path.lexists(full):
            return ""
        if not self.within(full, self.project):
            return f"deletes {full}, which is outside the project folder"
        if os.path.isdir(full) and unsaved(self.project, [full]):
            return f"deletes {full} with changes that no commit has"
        return ""


def flags(args):
    """The letters of short options, and the long ones."""
    short = "".join(a[1:] for a in args if re.match(r"-\w", a))
    return short, {a.split("=")[0] for a in args if a.startswith("--")}


def git_loss(args, place):
    cwd = place.now
    while args and args[0].startswith("-"):
        if args[0] == "-C" and len(args) > 1:
            cwd = place.path(args[1]) or cwd
        args = args[2:] if args[0] in ("-C", "-c", "--git-dir", "--work-tree") else args[1:]
    if not args:
        return ""
    what, args = args[0], args[1:]
    short, long = flags(args)
    named = [a for a in args if not a.startswith("-")]
    if what == "push":
        if "f" in short or "--force" in long or any(a.startswith("+") for a in named) or "--mirror" in long:
            return "overwrites the history of a remote branch"
        if "d" in short or "--delete" in long or any(a.startswith(":") for a in named) or "--prune" in long:
            return "deletes a remote branch or tag"
    if what == "reset" and "--hard" in long and unsaved(cwd):
        return "discards changes that no commit has"
    if what in ("checkout", "restore", "switch"):
        if what == "restore" and ("--staged" in long or "S" in short) and not ("--worktree" in long or "W" in short):
            return ""
        paths = args[args.index("--") + 1:] if "--" in args else named if what == "restore" else [a for a in named if a in (".", "./", "*", ":/")]
        broad = [p for p in paths if p in (".", "./", "*", ":/") or os.path.isdir(os.path.join(cwd, p))]
        if (broad and unsaved(cwd, broad)) or (what != "restore" and ("f" in short or long & {"--force", "--discard-changes"}) and unsaved(cwd)):
            return "discards changes that no commit has"
    if what == "clean" and ("f" in short or "--force" in long) and not ("n" in short or "--dry-run" in long):
        return "deletes files that are not under version control"
    if what == "branch" and ("D" in short or ("d" in short or "--delete" in long) and ("f" in short or "--force" in long)):
        return "deletes a branch even if its commits are nowhere else"
    if what == "stash" and named[:1] in (["drop"], ["clear"]):
        return "deletes changes that were set aside"
    if what in ("filter-branch", "filter-repo") or what == "reflog" and "expire" in named or what == "gc" and "--prune=now" in args or what == "update-ref" and "d" in short:
        return "rewrites or removes history for good"
    if what == "worktree" and "remove" in named and ("f" in short or "--force" in long):
        return "deletes a working copy together with its changes"
    return ""


def sql_loss(text):
    m = SQL.search(text)
    if m:
        return f"erases data in a database ({re.sub(chr(10), ' ', m[0])[:60]})"
    return next(("deletes all rows of a table (DELETE without WHERE)" for m in DELETE.finditer(text) if not re.search(r"\bwhere\b", m[0], re.I)), "")


def one(w, listed, before, place):
    """What one simple command would destroy."""
    name, args = w[0], w[1:]
    short, long = flags(args)
    named = [a for a in args if not a.startswith("-")]
    if name in SHELLS:
        code = next((args[i + 1] for i, a in enumerate(args[:-1]) if re.fullmatch(r"-\w*c", a)), "")
        return look(code, place)
    if name == "eval":
        return look(" ".join(args), place)
    if name == "ssh" and len(named) > 1:
        return look(" ".join(named[1:]), Place(place.now, remote=True))
    if name == "rm":
        if listed and re.search("[rR]", short) and not named and not any(m in before for m in MADE):
            return "deletes folders from a list that nobody has seen"
        if re.search("[rR]", short) or "--recursive" in long:
            return next(filter(None, map(place.loss, named)), "")
        wide = [a for a in named if re.fullmatch(r"(\S*/)?\*", a)]
        return next(filter(None, map(place.loss, wide)), "") or ("deletes all files of the project folder" if any(place.path(a) == place.project for a in wide) else "")
    if name == "git":
        return git_loss(args, place)
    if name == "find" and ("-delete" in args or re.search(r"-exec(dir)? (sudo )?rm\b", " ".join(args))):
        first = next((i for i, a in enumerate(args) if a.startswith("-") or a in "(!"), len(args))
        some = any(a in ("-name", "-iname", "-path", "-regex", "-empty", "-wholename") for a in args)
        if any(m in args for m in MADE):
            return ""
        for p in args[:first] or ["."]:
            full = place.path(p)
            if not full or any(place.within(full, t) for t in place.temp):
                continue
            wide = place.within(place.home, full) or full.count("/") < 2
            if wide or not some and (not place.within(full, place.project) or full in (place.project, place.start)):
                return f"deletes files all over {full}"
        return ""
    if name in ("chmod", "chown") and "R" in short:
        full = [place.path(a) for a in named[1:]]
        if any(p and (place.within(place.home, p) or p.count("/") < 2) for p in full):
            return "changes the access rights of a system folder or the whole home folder"
    line = " ".join([name, *args])
    return next((why for pattern, why in TOOLS if pattern.search(line)), "")


def look(command, place):
    text, bodies = bare(command)
    parts, before = words(text), ""
    for sign, w in parts:
        place.learn(w)
        run, listed = unwrap(w)
        if run and run[0] == "cd":
            place.now = (place.path(run[1]) if len(run) > 1 else place.home) or place.now
        elif run and run[0] != "#":
            why = one(run, listed, before if "|" in sign else "", place)
            if why:
                return why
        for x in w:  # a command inside a quoted text is run as well
            for inner in re.findall(r"\$\(([^()]*)\)", x):
                why = look(inner, place) if "rm" in inner or "git" in inner else ""
                if why:
                    return why
        before = (before + " " if "|" in sign else "") + " ".join(w)
    everything = [x for _, w in parts for x in w]
    if any(os.path.basename(x) in DATABASES for x in everything) or re.search(r"\b(wrangler d1 execute|supabase db (query|execute))", text):
        if ":memory:" not in everything:
            found = sql_loss("\n".join([" ".join(w) for _, w in parts if w[0] not in ("grep", "rg", "git")] + [b for _, b in bodies]))
            if found:
                return found
    for line, body in bodies:
        if any(w and os.path.basename(w[0]) in SHELLS for w in (unwrap(x)[0] for _, x in words(line.split("<<")[0]))):
            why = look(body, place)
            if why:
                return why
    return ""


HINT = re.compile(r"\b(rm|git|find|chmod|chown|drop\w*|truncate|delete\w*|destroy|remove|reset\w*|uninstall|unpublish|terminate-|prune|down|flush\w*|mkfs|newfs|wipefs|dd|diskutil|crontab|shred|rb|wipe|fresh|schema:load|force-reset|sync)|rm\b|db:|schema:", re.I)


def danger(command, cwd=""):
    """What the command would destroy, in a few words, or ""."""
    if not HINT.search(command):
        return ""
    return look(command, Place(cwd))


# Shortening

NOISY = re.compile(r"^(npm|pnpm|yarn|bun|npx|pnpx|bunx|vitest|jest|mocha|playwright|cypress|tsc|eslint|webpack|vite|next|turbo|nx|pytest|tox|nox|pip3?|uv|poetry|conda|cargo|go|make|cmake|ninja|gradlew?|mvnw?|docker|podman|xcodebuild|swift|"
                   r"dotnet|bundle|rspec|gem|composer|phpunit|brew|apt|apt-get|dnf|apk|curl|wget|ffmpeg|flutter|dart|mix|sbt|terraform|tofu|ctest|bazel)$")
PYTHON = re.compile(r"^python[\d.]*$")
NOT_NOISE = {"docker": {"logs", "inspect", "exec", "run", "ps", "images", "cat"}, "podman": {"logs", "inspect", "exec", "run", "ps", "images"}, "npm": {"view", "ls", "list", "audit", "outdated", "config", "help"},
             "pnpm": {"view", "ls", "list", "audit", "outdated", "why"}, "yarn": {"why", "list", "info", "audit"}, "pip": {"show", "list", "freeze"}, "pip3": {"show", "list", "freeze"}, "go": {"doc", "list", "env", "run"},
             "cargo": {"tree", "metadata", "run", "doc"}, "terraform": {"show", "output", "state", "plan"}, "tofu": {"show", "output", "state", "plan"}, "brew": {"info", "list", "search"}, "uv": {"run", "tree"},
             "bun": {"run"}, "swift": {"run"}, "dotnet": {"run"}, "gem": {"list"}, "poetry": {"show", "run"}, "make": {"help"}, "dart": {"run"}}
HARMLESS = {"cd", "echo", "export", "set", "true", "source", ".", "mkdir", "sleep", "pwd", "exit", "tail", "head", "tee", "cat", "sort", "uniq", "#", "test", "["}
ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]|\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)|\x1b[()][A-Z0-9]")
PASSED = re.compile(r"^\s*(?:[✓✔√]\s|ok \d+\b|--- PASS|=== (?:RUN|PAUSE|CONT)|PASS\b|test .* \.\.\. ok$|\S+::\S+ PASSED\b.*|(?:\S+|\w+ \([\w.]+\)) \.\.\. ok$|\[\s+(?:OK|RUN)\s+\])")
STEPS = re.compile(r"^\s*(?:Downloading|Downloaded|Collecting|Fetching|Fetched|Using cached|Requirement already satisfied|Obtaining|Preparing|Compiling|Checking|Unpacking|Selecting previously|Setting up|Get:\d+|Hit:\d+|Pulling fs layer|"
                   r"Waiting|Verifying Checksum|Download complete|Pull complete|Extracting|Resolving|Receiving objects|Resolving deltas|\w+: (?:Pulling|Waiting|Verifying|Download|Pull|Extracting)|[|/\\-]\s|[\s#=>.\-█▓▒░━╸]*\d{1,3}(?:\.\d+)?\s?%)")
TROUBLE = re.compile(r"error|fail|warn|exception|traceback|panic|fatal|denied|not found|undefined|cannot|unable|assert|expected|received|✕|✗|✘|×|●|^E\s|^\s*at\s|:\d+:\d+", re.I)
SHORT, HEAD, TAIL, TROUBLES = 120, 25, 60, 150  # lines
OUTPUTS = Path(tempfile.gettempdir()) / f"taskoutfit-{os.getuid() if hasattr(os, 'getuid') else 0}"


def noisy(command):
    """Only tests, builds, installers and downloads: a file, a list or a log the model asked for stays whole."""
    found = False
    for sign, w in words(bare(command)[0]):
        w, _ = unwrap(w)
        if not w or w[0] in HARMLESS and not (w[0] in ("cat", "head", "tail") and "|" not in sign):
            continue
        name, rest = w[0], [a for a in w[1:] if not a.startswith("-")]
        if PYTHON.match(name):
            name, rest = (w[2], w[3:]) if len(w) > 2 and w[1] == "-m" else ("", [])
            if name not in ("pytest", "unittest", "pip"):
                return False
        elif not NOISY.match(name) or rest and rest[0] in NOT_NOISE.get(name, ()):
            return False
        if name in ("curl", "wget") and not re.search(r"\s(-\w*[oO]\b|--output|--remote-name)|^wget", " ".join(w)):
            return False  # the answer of a server is what was asked for
        found = True
    return found


def shorten(command, output):
    """The output without what says nothing, or "" if it is to stay as it is. Lines about errors and warnings stay; the full text is kept in a file."""
    if len(output) < 3000 or not noisy(command):
        return ""
    out, passed, steps, last, times = [], 0, 0, None, 0

    def close():
        if times > 1:
            out[-1] = f"{last}  (×{times})"
    for line in ANSI.sub("", output).replace("\r\n", "\n").split("\n"):
        line = line.rstrip("\r").rsplit("\r", 1)[-1].rstrip()
        bad = TROUBLE.search(line)
        if not bad and PASSED.match(line):
            passed += 1
            continue
        if not bad and STEPS.match(line):
            steps += 1
            continue
        if line == last:
            times += 1
            continue
        close()
        out.append(line)
        last, times = line, 1
    close()
    left = 0
    if len(out) > SHORT:
        keep, extra = set(range(HEAD)) | set(range(len(out) - TAIL, len(out))), 0
        for i in range(HEAD, len(out) - TAIL):
            if TROUBLE.search(out[i]):
                if extra >= TROUBLES:
                    left += 1
                else:
                    extra += len({i - 1, i, i + 1, i + 2} - keep)
                    keep |= {i - 1, i, i + 1, i + 2}
        short, gap = [], 0
        for i, line in enumerate(out):
            if i in keep:
                if gap:
                    short.append(f"[… {gap} lines]")
                short.append(line)
                gap = 0
            else:
                gap += 1
        out = short
    text = "\n".join(out).strip("\n")
    if len(text) > 0.75 * len(output):
        return ""
    OUTPUTS.mkdir(mode=0o700, exist_ok=True)
    for old in OUTPUTS.glob("*.txt"):
        if time.time() - old.stat().st_mtime > 86400:
            old.unlink(missing_ok=True)
    full = OUTPUTS / f"{time.time_ns()}.txt"
    full.write_text(output, encoding="utf-8", errors="replace")
    full.chmod(0o600)
    gone = [f"{n} {what}" for n, what in ((passed, "lines about passed tests"), (steps, "lines about progress"), (left, "more lines that mention errors or warnings")) if n]
    return f"{text}\n[taskoutfit shortened this output{': left out ' + ', '.join(gone) if gone else ''}. Full text: {full}]"
