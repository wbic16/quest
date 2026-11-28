#!/bin/bash
# Extraction sequence for Paper 091, in the house's order:
# extract -> regen -> final build. Mirrors p092/run_extract.sh.
set -euo pipefail
cd ~/workspace/research-tracker/epistemic
python3 extract_registry.py 2>&1 | tail -30
python3 regen_section4.py 2>&1 | tail -12
cd ~/workspace/research-tracker
python3 build_research_phext.py
sha256sum research.phext
