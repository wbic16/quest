#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p018
cp -r ~/research-tracker-epistemic-p017 ~/research-tracker-epistemic-p018
cd ~/research-tracker-epistemic-p018
rm -rf .lake build-p017.log
python3 ~/splice_registry.py ~/research-tracker-epistemic-p018 ~/RegistryData.lean
echo "=== BUILD ==="
lake build 2>&1 | tail -4
echo "=== AXIOM CHECK ==="
lake env lean checks/Axioms.lean 2>&1 | tail -20
echo "=== DONE ==="
