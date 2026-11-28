#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p029
cp -r ~/research-tracker-epistemic-p021 ~/research-tracker-epistemic-p029
cd ~/research-tracker-epistemic-p029
rm -rf .lake build-p021.log
python3 ~/splice_registry.py ~/research-tracker-epistemic-p029 ~/RegistryData.lean
grep -c "id :=" ~/research-tracker-epistemic-p029/Mvo/RegistryData.lean
if pgrep -f "lake build" >/dev/null; then echo "ALREADY RUNNING"; exit 0; fi
nohup bash -c 'export PATH="$HOME/.elan/bin:$PATH"; cd ~/research-tracker-epistemic-p029; lake build > ~/p029_lake.log 2>&1; echo "BUILD_EXIT=$?" >> ~/p029_lake.log; lake env lean checks/Axioms.lean >> ~/p029_lake.log 2>&1; echo "AXIOM_EXIT=$?" >> ~/p029_lake.log; cd ~/mvo-epistemic; python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean >> ~/p029_lake.log 2>&1; lake build >> ~/p029_lake.log 2>&1; echo "STANDING_BUILD_EXIT=$?" >> ~/p029_lake.log; lake env lean checks/Axioms.lean >> ~/p029_lake.log 2>&1; echo "STANDING_AXIOM_EXIT=$?" >> ~/p029_lake.log; echo "ALL_DONE" >> ~/p029_lake.log' >/dev/null 2>&1 &
echo "STARTED pid $!"
