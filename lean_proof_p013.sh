#!/bin/bash
set -e
cd ~/research-tracker-epistemic-p013 2>/dev/null || { echo "DIR MISSING"; exit 1; }
export PATH="$HOME/.elan/bin:/root/.elan/bin:$PATH"
which lake lean || ls ~/.elan/bin 2>/dev/null || echo "no elan in HOME=$HOME"
lake build 2>&1 | tail -5
echo "=== AXIOM CHECK ==="
lake env lean checks/Axioms.lean 2>&1 | tail -20
