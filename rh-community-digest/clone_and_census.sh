#!/bin/bash
# Clone leanprover-community/riemann-hypothesis on ni-knight and census it.
set -u
cd ~
export PATH="$HOME/.elan/bin:$PATH"
unset http_proxy https_proxy HTTP_PROXY HTTPS_PROXY

if [ ! -d ~/riemann-hypothesis/.git ]; then
  echo "=== CLONE ==="
  git clone https://github.com/leanprover-community/riemann-hypothesis.git ~/riemann-hypothesis 2>&1 | tail -5
else
  echo "=== ALREADY PRESENT ==="
fi
cd ~/riemann-hypothesis || exit 1
echo "=== HEAD ==="
git rev-parse HEAD
git branch --show-current
git log -1 --format='%H %ad %an %s' --date=iso
echo "=== REMOTE ==="
git remote -v | head -2
echo "=== SIZE ==="
du -sh . .git
echo "=== CENSUS ==="
echo "total files: $(find . -path ./.git -prune -o -type f -print | wc -l)"
echo "lean files: $(find . -path ./.git -prune -o -type f -name '*.lean' -print | wc -l)"
echo "lean LOC: $(find . -path ./.git -prune -o -type f -name '*.lean' -print | xargs wc -l | tail -1)"
echo "=== TOP LEVEL ==="
ls -la
echo "=== TREE (dirs, depth 3) ==="
find . -path ./.git -prune -o -type d -print | sort | head -60
echo "=== TOOLCHAIN ==="
cat lean-toolchain 2>/dev/null || echo "no lean-toolchain"
echo "=== LAKEFILE ==="
cat lakefile.lean 2>/dev/null; cat lakefile.toml 2>/dev/null
echo "=== LAKE MANIFEST (pins) ==="
cat lake-manifest.json 2>/dev/null | head -80
echo "=== README head ==="
head -100 README.md 2>/dev/null
echo "=== GIT LOG (last 25) ==="
git log --format='%ad %an %s' --date=short | head -25
echo "=== CONTRIBUTORS ==="
git shortlog -sn | head -15
echo "=== FIRST/LAST COMMIT ==="
git log --reverse --format='%ad %s' --date=short | head -2
git log --format='%ad' --date=short | head -1
echo "=== SORRY/ADMIT/AXIOM SCAN (source .lean only) ==="
grep -rn --include='*.lean' -E '\bsorry\b' . | grep -v '/.lake/' | wc -l
grep -rn --include='*.lean' -E '\badmit\b' . | grep -v '/.lake/' | wc -l
grep -rn --include='*.lean' -E '^\s*axiom\b' . | grep -v '/.lake/' | wc -l
echo "--- sorry locations ---"
grep -rn --include='*.lean' -E '\bsorry\b' . | grep -v '/.lake/' | head -40
echo "--- axiom locations ---"
grep -rn --include='*.lean' -E '^\s*axiom\b' . | grep -v '/.lake/' | head -20
echo "=== IMPORTS of top-level/main files ==="
for f in $(find . -maxdepth 2 -name '*.lean' | grep -v '/.lake/' | sort); do echo "--- $f"; grep -E '^import' "$f" | head -20; done
echo "=== ALL DISTINCT IMPORT LINES ==="
grep -rh --include='*.lean' -E '^import' . | grep -v '/.lake/' | sort | uniq -c | sort -rn | head -40
echo "DONE"
