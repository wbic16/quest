#!/bin/bash
set -x
pkill -f ranch_build.sh; pkill -f "lake exe cache"; sleep 1
cd ~
if [ ! -f lean-4.33.1-linux.tar.zst ]; then
  curl -sL --retry 2 -o lean-4.33.1-linux.tar.zst "https://github.com/leanprover/lean4/releases/download/v4.33.1/lean-4.33.1-linux.tar.zst"
fi
ls -la lean-4.33.1-linux.tar.zst
sha256sum lean-4.33.1-linux.tar.zst
mkdir -p tc-extract && tar --zstd -xf lean-4.33.1-linux.tar.zst -C tc-extract 2>/dev/null || (unzstd -q -f lean-4.33.1-linux.tar.zst -o lean-4.33.1-linux.tar && tar -xf lean-4.33.1-linux.tar -C tc-extract)
ls tc-extract/
TC=~/.elan/toolchains/leanprover--lean4---v4.33.1
rm -rf "$TC" && mkdir -p "$TC"
cp -r tc-extract/lean-4.33.1-linux/* "$TC"/
ls "$TC"
export PATH="$HOME/.elan/bin:$PATH"
cd ~/rh-artifact/x/lean && lean --version && lake --version
