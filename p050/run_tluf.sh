#!/bin/bash
# TLUF solver leg for Paper 050, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p050-before.phext ~/p050-after.phext
sha256sum ~/p050-before.phext ~/p050-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p050-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p050-before.phext ~/p050-after.phext
echo "preserve exit: $?"
