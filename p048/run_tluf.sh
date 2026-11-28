#!/bin/bash
# TLUF solver leg for Paper 048, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p048-before.phext ~/p048-after.phext
sha256sum ~/p048-before.phext ~/p048-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p048-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p048-before.phext ~/p048-after.phext
echo "preserve exit: $?"
