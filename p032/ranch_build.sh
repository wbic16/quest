#!/bin/bash
export PATH="$HOME/.elan/bin:$PATH"
cd ~/rh-artifact/x/lean
echo "=== elan install v4.33.1 ==="
elan toolchain install leanprover/lean4:v4.33.1 2>&1 | tail -2
lean --version
echo "=== lake exe cache get (clones deps, fetches mathlib oleans) ==="
lake exe cache get 2>&1 | tail -5
echo "cache get exit: $?"
ls .lake/packages/ 2>/dev/null
du -sh .lake 2>/dev/null
echo "=== lake build Main ==="
date
lake build Main 2>&1 | tail -15
echo "build exit: $?"
date
