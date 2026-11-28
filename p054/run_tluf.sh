#!/bin/bash
# TLUF solver leg for Paper 053, run on ni-knight.
set -u
BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1)
echo "binary: $BIN"
ls -la ~/p054-before.phext ~/p054-after.phext
sha256sum ~/p054-before.phext ~/p054-after.phext
echo "=== CHECK ==="
"$BIN" check ~/p054-after.phext
echo "check exit: $?"
echo "=== PRESERVE ==="
"$BIN" preserve ~/p054-before.phext ~/p054-after.phext
echo "preserve exit: $?"
