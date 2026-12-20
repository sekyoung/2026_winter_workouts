#!/usr/bin/env bash
# Build a throwaway practice repo for one git-lab drill.
# Usage: ./make_sandbox.sh <scenario> [dir]
#   scenarios: basics | conflict | rebase | lost | bisect
# Default dir: /tmp/git-sandbox-<scenario>. An existing dir of that name is replaced.
set -euo pipefail
scenario=${1:?usage: $0 basics|conflict|rebase|lost|bisect [dir]}
dir=${2:-/tmp/git-sandbox-$scenario}
rm -rf "$dir"; mkdir -p "$dir"; cd "$dir"
git init -q -b main
git config user.name "Sandbox"; git config user.email "sandbox@example.com"
c() { git add -A; git commit -qm "$1"; }

cat > model.py <<'PY'
def step(x, dt):
    return x + dt * (-x)
PY
printf '# Sandbox\n\nA tiny decay model.\n' > README.md
c "Add decay model"

case $scenario in
basics) ;;
conflict)
  git switch -qc feature/rk2
  cat > model.py <<'PY'
def step(x, dt):
    k1 = -x
    k2 = -(x + dt * k1)
    return x + dt * 0.5 * (k1 + k2)
PY
  c "Use RK2 (Heun) step"
  git switch -q main
  cat > model.py <<'PY'
def step(x, dt, rate=1.0):
    return x + dt * (-rate * x)
PY
  c "Add decay rate parameter"
  echo "Now run: git merge feature/rk2   (it will conflict in model.py)";;
rebase)
  git switch -qc feature/plot
  for i in 1 2 3 4; do echo "# wip $i" >> plot.py; c "wip $i"; done
  echo "def plot(x): print(x)" >> plot.py; c "fix typo"
  git switch -q main
  echo "MIT" > LICENSE; c "Add license"
  git switch -q feature/plot
  echo "Now: squash the 5 commits on feature/plot into one, then rebase onto main";;
lost)
  for i in 1 2 3; do echo "result $i" >> results.txt; c "Record result $i"; done
  git reset -q --hard HEAD~3
  echo "Three commits were just 'lost' with reset --hard. Get them back (hint: reflog).";;
bisect)
  cat > test.sh <<'SH'
#!/usr/bin/env bash
python3 -c "from model import step; import sys; sys.exit(0 if abs(step(1.0, 0.1) - 0.9) < 1e-12 else 1)"
SH
  chmod +x test.sh; c "Add test script"
  for i in $(seq 1 30); do
    if [ "$i" -eq 19 ]; then sed -i.bak 's/(-x)/(-1.01 * x)/' model.py && rm -f model.py.bak; fi
    echo "change $i" >> CHANGELOG; c "Change $i"
  done
  echo "test.sh now fails. Find the first bad commit with git bisect run ./test.sh";;
*) echo "unknown scenario: $scenario" >&2; exit 1;;
esac
echo "Sandbox ready in $dir"
