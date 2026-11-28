#!/bin/bash
# TLUF solver leg for Paper 046, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p047-before.phext ~/p047-after.phext
sha256sum ~/p047-before.phext ~/p047-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p047-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p047-before.phext ~/p047-after.phext
echo "preserve exit: $?"
