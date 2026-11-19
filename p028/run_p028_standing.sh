#!/bin/bash
export PATH="$HOME/.elan/bin:$PATH"
cd ~/mvo-epistemic
python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean
lake build > ~/p028_standing.log 2>&1
echo "BUILD_EXIT=$?" >> ~/p028_standing.log
lake env lean checks/Axioms.lean >> ~/p028_standing.log 2>&1
echo "AXIOM_EXIT=$?" >> ~/p028_standing.log
echo "STANDING_DONE" >> ~/p028_standing.log
