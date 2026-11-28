#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p040
cp -r ~/p040-stage/epistemic ~/research-tracker-epistemic-p040
cd ~/research-tracker-epistemic-p040
rm -rf .lake
python3 ~/splice_registry.py ~/research-tracker-epistemic-p040 ~/RegistryData.lean
grep -c "id :=" ~/research-tracker-epistemic-p040/Mvo/RegistryData.lean || true
nohup bash -c 'export PATH="$HOME/.elan/bin:$PATH"; cd ~/research-tracker-epistemic-p040; lake build > ~/p040_lake.log 2>&1; echo "BUILD_EXIT=$?" >> ~/p040_lake.log; lake env lean checks/Axioms.lean >> ~/p040_lake.log 2>&1; echo "AXIOM_EXIT=$?" >> ~/p040_lake.log; rm -rf ~/mvo-epistemic; cp -r ~/p040-stage/epistemic ~/mvo-epistemic; cd ~/mvo-epistemic; rm -rf .lake; python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean >> ~/p040_lake.log 2>&1; lake build >> ~/p040_lake.log 2>&1; echo "STANDING_BUILD_EXIT=$?" >> ~/p040_lake.log; lake env lean checks/Axioms.lean >> ~/p040_lake.log 2>&1; echo "STANDING_AXIOM_EXIT=$?" >> ~/p040_lake.log; echo "ALL_DONE" >> ~/p040_lake.log' >/dev/null 2>&1 &
echo "STARTED pid $!"
