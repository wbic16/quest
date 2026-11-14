#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p021
cp -r ~/research-tracker-epistemic-p020 ~/research-tracker-epistemic-p021
cd ~/research-tracker-epistemic-p021
rm -rf .lake build-p020.log
python3 ~/splice_registry.py ~/research-tracker-epistemic-p021 ~/RegistryData.lean
echo "=== BUILD ==="
lake build 2>&1 | tail -4
echo "=== AXIOM CHECK ==="
lake env lean checks/Axioms.lean 2>&1 | tail -20
echo "=== STANDING COPY ==="
cd ~/mvo-epistemic
python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean
lake build 2>&1 | tail -4
lake env lean checks/Axioms.lean 2>&1 | tail -20
echo "=== DONE ==="
