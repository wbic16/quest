#!/bin/bash
set -e
mkdir -p ~/research-tracker-epistemic-p013
cd ~/research-tracker-epistemic-p013
tar -xzf ~/epistemic-p013.tar.gz --strip-components=1
export PATH="$HOME/.elan/bin:$PATH"
echo "toolchain: $(cat lean-toolchain)"
lake build 2>&1 | tail -4
echo "=== AXIOM CHECK ==="
lake env lean checks/Axioms.lean 2>&1 | tail -20
echo "=== DONE ==="
