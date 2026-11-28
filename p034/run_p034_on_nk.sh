#!/bin/bash
# P034 chain moved hub -> ni-knight at Will's direction (2026-11-21 20:24 CST,
# "Move P034 phase 1 to ni-knight too"). Resume-first: this script was launched
# and verified advancing BEFORE the hub chain2 was stopped.
# Sequence is chain2's own, run in sequence on ni-knight:
#   phase 1 build + axioms in ~/research-tracker-epistemic-p034 (tree rsynced
#   from the hub with modules 1-5 oleans), then the standing phase (splice the
#   1243-entry ~/RegistryData.lean into ni-knight's ~/mvo-epistemic, build,
#   axioms) - the same standing phase the stood-down guard script staged.
# All markers append to ~/p034_lake.log ON NI-KNIGHT.
LOG=~/p034_lake.log
export PATH="$HOME/.elan/bin:$PATH"
echo "=== P034 CHAIN ON ni-knight $(date) - moved from aletheia-core at Will's direction 2026-11-21 20:24 CST; phase 1 resumed from rsynced tree ===" >> $LOG
cd ~/research-tracker-epistemic-p034
lake build >> $LOG 2>&1; echo "BUILD_EXIT=$?" >> $LOG
lake env lean checks/Axioms.lean >> $LOG 2>&1; echo "AXIOM_EXIT=$?" >> $LOG
cd ~/mvo-epistemic
python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean >> $LOG 2>&1
lake build >> $LOG 2>&1; echo "STANDING_BUILD_EXIT=$?" >> $LOG
lake env lean checks/Axioms.lean >> $LOG 2>&1; echo "STANDING_AXIOM_EXIT=$?" >> $LOG
echo "ALL_DONE" >> $LOG
