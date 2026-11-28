#!/bin/bash
cd ~/rh-artifact
mkdir -p x && tar xzf lean.tar.gz -C x && echo "extracted"
cat x/lean/lean-toolchain
echo "=== lakefile.toml ==="
cat x/lean/lakefile.toml
echo "=== top dirs by file count ==="
find x/lean -type d -name .lake -prune -o -type f -name "*.lean" -print | cut -d/ -f1-4 | sort | uniq -c | sort -rn | head -15
echo "=== .lake present? ==="
ls x/lean/.lake 2>/dev/null | head; du -sh x/lean
echo "=== json file ==="
find x -name "*.json" | head
