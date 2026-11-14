#!/bin/bash
cd ~/research-tracker-epistemic-p013 || exit 1
if pgrep -f "lake build" >/dev/null; then echo "ALREADY RUNNING"; exit 0; fi
nohup bash -c 'export PATH="$HOME/.elan/bin:$PATH"; lake build > ~/p013_lake.log 2>&1; echo "BUILD_EXIT=$?" >> ~/p013_lake.log; lake env lean checks/Axioms.lean >> ~/p013_lake.log 2>&1; echo "AXIOM_EXIT=$?" >> ~/p013_lake.log' >/dev/null 2>&1 &
echo "STARTED pid $!"
