#!/bin/bash
set -e
export PATH="$HOME/.elan/bin:$PATH"
rm -rf ~/research-tracker-epistemic-p018
cp -r ~/research-tracker-epistemic-p017 ~/research-tracker-epistemic-p018
cd ~/research-tracker-epistemic-p018
rm -rf .lake build-p017.log
python3 ~/splice_registry.py ~/research-tracker-epistemic-p018 ~/RegistryData.lean
if pgrep -f "lake build" >/dev/null; then echo "ALREADY RUNNING"; exit 0; fi
nohup bash -c 'export PATH="$HOME/.elan/bin:$PATH"; cd ~/research-tracker-epistemic-p018; lake build > ~/p018_lake.log 2>&1; echo "BUILD_EXIT=$?" >> ~/p018_lake.log; lake env lean checks/Axioms.lean >> ~/p018_lake.log 2>&1; echo "AXIOM_EXIT=$?" >> ~/p018_lake.log' >/dev/null 2>&1 &
echo "STARTED pid $!"
