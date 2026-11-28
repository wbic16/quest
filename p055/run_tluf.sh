#!/bin/bash
# TLUF solver leg for Paper 055, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p055-before.phext ~/p055-after.phext
sha256sum ~/p055-before.phext ~/p055-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p055-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p055-before.phext ~/p055-after.phext
echo "preserve exit: $?"
