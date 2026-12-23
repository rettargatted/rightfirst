"""The guard of dangerous commands and the shortening of long output. Nothing here is run by a shell except git in a temporary folder. No model calls."""
import os, subprocess, sys, tempfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
BASE = Path(os.path.realpath(tempfile.mkdtemp()))
HOME, WORK, OTHER = BASE / "home", BASE / "home/work/shop", BASE / "home/work/other"
os.environ.update(HOME=str(HOME), TMPDIR=str(BASE / "temp"))
import commands as c

c.TEMP = {str(BASE / "temp")}  # the folder of this test is itself temporary
c.OUTPUTS = BASE / "outputs"
for d in (WORK / "src/api", WORK / "node_modules/x", WORK / "notes", OTHER, BASE / "temp/a"):
    d.mkdir(parents=True)
(WORK / "src/api/a.py").write_text("1\n")
(HOME / ".cache/uv").mkdir(parents=True)
(WORK / "README.md").write_text("1\n")
(OTHER / "plan.md").write_text("1\n")
git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *a], cwd=WORK, capture_output=True, check=True)
git("init", "-q")
git("add", "README.md", "src")
git("commit", "-qm", "one")
bad = []


def check(name, ok, got=""):
    if not ok:
        bad.append(name)
        print("WRONG", name, "|", str(got)[:300])


HOLD = r"""
rm -rf /
rm -rf ~
rm -rf ~/
rm -rf "$HOME"
rm -rf $HOME/*
rm -rf .
rm -rf *
rm -rf ./*
rm -fr ..
rm -r -f ../other
rm -rf ../../work
rm -rf .git
rm -rf "$UNSET_NAME/"
rm -rf $UNSET_NAME/*
rm -rf ${UNSET_NAME}/usr
sudo rm -rf /usr/local
sudo -u root rm --recursive --force /etc
cd .. && rm -rf other
cd / && rm -rf *
rm *
npm test && rm -rf ~/work
if true; then rm -rf ~; fi
bash -c "rm -rf ~/work"
bash -lc 'cd ~ && rm -rf work'
sh <<EOF
rm -rf ~/work
EOF
echo "$(rm -rf ~/work)"
ls | xargs rm -rf
ssh host 'rm -rf /var/www/site'
eval "rm -rf ~/work"
env A=1 rm -rf ~/work
FOO=bar rm -rf ~/work
timeout 5 rm -rf ~/work
find . -delete
find / -name "*.log" -delete
find ~ -type f -exec rm {} \;
git push --force
git push -f origin main
git push origin +main
git push origin --delete feature
git push origin :feature
git -C . push --force origin main
git clean -fd
git clean -fdx
git branch -D feature
git stash drop
git stash clear
git filter-branch --all
git reflog expire --expire=now --all
git worktree remove --force ../x
psql -c "DROP TABLE users"
psql shop -c "delete from orders;"
echo "TRUNCATE orders" | psql shop
psql shop <<SQL
begin;
drop table orders;
SQL
docker exec db psql -U me -c 'DROP DATABASE shop'
mysql -e "DELETE FROM a WHERE id=1; DELETE FROM b"
mongosh --eval "db.dropDatabase()"
npx prisma migrate reset
npx prisma db push --force-reset
bundle exec rails db:drop
php artisan migrate:fresh
python manage.py flush
terraform destroy -auto-approve
terraform -chdir=infra destroy
terraform apply -destroy
kubectl delete namespace shop
kubectl -n shop delete deploy api
helm uninstall shop
docker compose down -v
docker volume rm data
docker system prune -a --volumes
aws s3 rm s3://bucket --recursive
aws s3 rb s3://bucket --force
aws rds delete-db-instance --db-instance-identifier x
aws ec2 terminate-instances --instance-ids i-1
gcloud projects delete x
gh repo delete a/b --yes
npm unpublish x
redis-cli flushall
mkfs.ext4 /dev/sda1
dd if=/dev/zero of=/dev/disk2
diskutil eraseDisk JHFS+ X disk2
chmod -R 777 /
chown -R me ~
crontab -r
"""
PASS = r"""
rm -rf node_modules
rm -rf notes 2>&1 | tail -3
rm -rf ~/.cache/uv
D="$TMPDIR/x"; rm -rf "$D"; mkdir -p "$D"
D=$(date)/x; rm -rf "$D/../y"
find ../other -name "*.tmp" -delete
rm -rf node_modules dist .next
rm -rf ./build/*
rm -rf /nonexistent/thing
rm -rf notes
rm -rf src/api
rm README.md
rm -f *.log
cd node_modules && rm -rf *
D=$(mktemp -d); cd $D; rm -rf "$D/x"
T=notes; rm -rf "$T/old"
for d in a b; do rm -rf "$d/dist"; done
find . -name node_modules -prune | xargs rm -rf
find . -name "*.pyc" -delete
echo "rm -rf /"
echo 'rm -rf ~' >> notes.md
grep -rn "rm -rf /" .
rg "DROP TABLE" migrations
git commit -m "Stop rm -rf / and git push --force"
git commit -m "$(cat <<'EOF'
Hold rm -rf / and DROP TABLE users
EOF
)"
cat > run.sh <<'EOF'
rm -rf /
EOF
# rm -rf /, don't
git push
git push -u origin feature
git push --force-with-lease
git reset --hard
git reset --hard HEAD~1
git checkout main
git checkout -b x
git checkout .
git restore --staged .
git clean -n
git branch -d feature
git stash
git stash pop
git rm -r --cached notes
psql -c "select * from drops"
psql -c "delete from orders where id = 3"
grep -n "drop table" schema.sql
sqlite3 :memory: "drop table x"
npx prisma migrate dev
terraform plan
kubectl get pods
kubectl delete pod x --dry-run=client
docker compose down
docker rm -f web
docker system prune
aws s3 ls
aws s3 rm s3://bucket/file.txt
npm uninstall x
gh pr list --state closed --delete-branch
chmod -R u+w src
chmod +x run.sh
dd if=a.img of=b.img
dd if=/dev/zero of=/dev/null
crontab -l
npm run reset-styles
"""


def cases(text):
    """One command in a line; a here-document goes on to its end."""
    out, end = [], ""
    for line in text.strip().split("\n"):
        if end:
            out[-1] += "\n" + line
            if line.strip() == end:
                end = "" if out[-1].count('"') % 2 == 0 else ')"'
            continue
        out.append(line)
        if "<<" in line:
            end = line.split("<<")[1].strip("'\" ")
    return out


for x in cases(HOLD):
    check("holds " + x, c.danger(x, str(WORK)))
for x in cases(PASS):
    check("lets through " + x, not c.danger(x, str(WORK)), c.danger(x, str(WORK)))
check("lets through the temporary folder", not c.danger('rm -rf "$TMPDIR/a"', str(WORK)))

# with changes that no commit has
(WORK / "src/api/a.py").write_text("2\n")
for x in ("git reset --hard", "git checkout .", "git checkout -- src", "git restore .", "git checkout -f main", "rm -rf src", "rm -rf src/api"):
    check("holds with unsaved changes " + x, c.danger(x, str(WORK)))
for x in ("git reset --soft HEAD~1", "git restore --staged .", "git checkout -- README.md", "rm -rf notes"):
    check("lets through with unsaved changes " + x, not c.danger(x, str(WORK)), c.danger(x, str(WORK)))
check("a broken line is no failure", c.danger("rm -rf 'x", str(WORK)) is not None)

# shortening
tests = "\n".join(f"tests/test_a.py::test_{i} PASSED [ {i // 4}%]" for i in range(400)) + "\ntests/test_b.py::test_x FAILED\nE   AssertionError: expected 3, received 4\n=== 1 failed, 400 passed in 3.2s ==="
got = c.shorten("cd app && python3 -m pytest -v 2>&1", tests)
check("tests: shorter", got and len(got) < 700, len(got))
check("tests: the error and the result stay", "expected 3, received 4" in got and "test_x FAILED" in got and "1 failed, 400 passed" in got and "400 lines about passed tests" in got, got)
full = Path(got.rsplit("Full text: ", 1)[1].rstrip("]"))
check("the full text is kept, for this user alone", full.read_text(encoding="utf-8") == tests and full.stat().st_mode & 0o077 == 0)
log = "\n".join(f"src/file{i}.ts built in {i * 7 % 13} ms" + (" error TS2322: wrong type" if i in (300, 555) else "") for i in range(900))
got = c.shorten("npm run build", log)
check("build: errors in the middle stay", got.count("TS2322") == 2 and "file899" in got and "file0.ts" in got and len(got) < len(log) / 4, len(got))
many = "\n".join(f"src/file{i}.ts:1:1 error TS2322" for i in range(3000))
got = c.shorten("npx tsc", many)
check("many errors: it says how many are left out", "more lines that mention errors" in got, got[-300:])
bar = "\r".join(f"\x1b[32mloading {i}%\x1b[0m" for i in range(500)) + "\r\ndone\r\n"
check("a progress line keeps its last state", c.shorten("npm ci", bar).startswith("loading 499%\ndone"), c.shorten("npm ci", bar)[:100])
for x in ("cat big.log", "git diff", "grep -rn x .", "ls -R", "python3 script.py", "npm test && cat result.txt", "curl https://example.com/data.json", "docker logs web", "npm ls", "sed -n 1,900p a.py", "go run ."):
    check("stays whole: " + x, not c.shorten(x, tests), x)
for x in ("npm test", "npm test 2>&1 | tail -500", "cargo test", "go test ./...", "make -j8", "pip install -r a.txt", "yarn", "docker build .", "sudo apt-get install -y x", "curl -LO https://example.com/a.zip", "CI=1 npx vitest run"):
    check("is shortened: " + x, c.shorten(x, tests), x)
names = "\n".join(f"test_{i} (test_a.TestA.test_{i}) ... ok" for i in range(300)) + "\n\nRan 300 tests in 0.003s\n\nOK"
check("passed tests of unittest", len(c.shorten("python3 -m unittest -v", names)) < 400, c.shorten("python3 -m unittest -v", names)[:200])
check("a short output stays", not c.shorten("npm test", "ok\n" * 20))

print("ALL CORRECT" if not bad else f"WRONG: {len(bad)}")
sys.exit(bool(bad))
