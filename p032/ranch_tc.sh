#!/bin/bash
pkill -f "elan toolchain install" ; sleep 2
rm -rf ~/.elan/toolchains/leanprover--lean4---v4.33.lock
echo "=== probe release asset ==="
curl -sIL --max-time 40 "https://github.com/leanprover/lean4/releases/download/v4.33.1/lean-4.33.1-linux.tar.zst" 2>&1 | grep -i -E "^HTTP|location|content-length" | head -8
echo "probe exit: $?"
