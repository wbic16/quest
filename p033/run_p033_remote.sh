#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p033
cp -r ~/research-tracker-epistemic-p021 ~/research-tracker-epistemic-p033
cd ~/research-tracker-epistemic-p033
rm -rf .lake build-p021.log
python3 ~/splice_registry.py ~/research-tracker-epistemic-p033 ~/RegistryData.lean
grep -c "id :=" ~/research-tracker-epistemic-p033/Mvo/RegistryData.lean
nohup bash -c 'export PATH="$HOME/.elan/bin:$PATH"; cd ~/research-tracker-epistemic-p033; lake build > ~/p033_lake.log 2>&1; echo "BUILD_EXIT=$?" >> ~/p033_lake.log; lake env lean checks/Axioms.lean >> ~/p033_lake.log 2>&1; echo "AXIOM_EXIT=$?" >> ~/p033_lake.log; cd ~/mvo-epistemic; python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean >> ~/p033_lake.log 2>&1; lake build >> ~/p033_lake.log 2>&1; echo "STANDING_BUILD_EXIT=$?" >> ~/p033_lake.log; lake env lean checks/Axioms.lean >> ~/p033_lake.log 2>&1; echo "STANDING_AXIOM_EXIT=$?" >> ~/p033_lake.log; echo "ALL_DONE" >> ~/p033_lake.log' >/dev/null 2>&1 &
echo "STARTED pid $!"
