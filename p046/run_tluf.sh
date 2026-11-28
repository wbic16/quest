#!/bin/bash
# TLUF solver leg for Paper 046, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p046-before.phext ~/p046-after.phext
sha256sum ~/p046-before.phext ~/p046-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p046-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p046-before.phext ~/p046-after.phext
echo "preserve exit: $?"
