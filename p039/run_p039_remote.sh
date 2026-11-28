#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p039
cp -r ~/p039-stage/epistemic ~/research-tracker-epistemic-p039
cd ~/research-tracker-epistemic-p039
rm -rf .lake
python3 ~/splice_registry.py ~/research-tracker-epistemic-p039 ~/RegistryData.lean
grep -c "id :=" ~/research-tracker-epistemic-p039/Mvo/RegistryData.lean || true
nohup bash -c 'export PATH="$HOME/.elan/bin:$PATH"; cd ~/research-tracker-epistemic-p039; lake build > ~/p039_lake.log 2>&1; echo "BUILD_EXIT=$?" >> ~/p039_lake.log; lake env lean checks/Axioms.lean >> ~/p039_lake.log 2>&1; echo "AXIOM_EXIT=$?" >> ~/p039_lake.log; rm -rf ~/mvo-epistemic; cp -r ~/p039-stage/epistemic ~/mvo-epistemic; cd ~/mvo-epistemic; rm -rf .lake; python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean >> ~/p039_lake.log 2>&1; lake build >> ~/p039_lake.log 2>&1; echo "STANDING_BUILD_EXIT=$?" >> ~/p039_lake.log; lake env lean checks/Axioms.lean >> ~/p039_lake.log 2>&1; echo "STANDING_AXIOM_EXIT=$?" >> ~/p039_lake.log; echo "ALL_DONE" >> ~/p039_lake.log' >/dev/null 2>&1 &
echo "STARTED pid $!"
