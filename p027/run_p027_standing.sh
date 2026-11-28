#!/bin/bash
export PATH="$HOME/.elan/bin:$PATH"
cd ~/mvo-epistemic
python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean
lake build > ~/p027_standing.log 2>&1
echo "BUILD_EXIT=$?" >> ~/p027_standing.log
lake env lean checks/Axioms.lean >> ~/p027_standing.log 2>&1
echo "AXIOM_EXIT=$?" >> ~/p027_standing.log
echo "STANDING_DONE" >> ~/p027_standing.log
