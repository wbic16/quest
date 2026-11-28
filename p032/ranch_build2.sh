#!/bin/bash
export PATH="$HOME/.elan/bin:$PATH"
cd ~/rh-artifact/x/lean
echo "=== cache get ==="; date
lake exe cache get 2>&1 | tail -4
echo "cache exit: ${PIPESTATUS[0]}"
ls .lake/packages 2>/dev/null; du -sh .lake 2>/dev/null
echo "=== build Main ==="; date
lake build Main 2>&1 | tail -12
echo "build exit: ${PIPESTATUS[0]}"
date
ls .lake/build/lib/lean/Main.olean 2>/dev/null || find .lake -name "Main.olean" | head -3
