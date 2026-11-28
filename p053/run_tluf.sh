#!/bin/bash
# TLUF solver leg for Paper 053, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p053-before.phext ~/p053-after.phext
sha256sum ~/p053-before.phext ~/p053-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p053-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p053-before.phext ~/p053-after.phext
echo "preserve exit: $?"
