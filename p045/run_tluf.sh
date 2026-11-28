#!/bin/bash
# TLUF solver leg for Paper 045, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p045-before.phext ~/p045-after.phext
sha256sum ~/p045-before.phext ~/p045-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p045-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p045-before.phext ~/p045-after.phext
echo "preserve exit: $?"
