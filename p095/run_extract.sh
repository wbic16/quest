#!/bin/bash
set -eu
cd ~/workspace/research-tracker/epistemic
python3 extract_registry.py 2>&1 | tail -5
python3 regen_section4.py
cd ~/workspace/research-tracker
python3 build_research_phext.py
sha256sum research.phext
