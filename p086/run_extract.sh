#!/bin/bash
set -e
cd ~/workspace/research-tracker/epistemic
python3 extract_registry.py > ~/workspace/thirst-quest/p086/extraction_log.txt 2>&1
python3 regen_section4.py >> ~/workspace/thirst-quest/p086/extraction_log.txt 2>&1
cd ~/workspace/research-tracker
python3 build_research_phext.py >> ~/workspace/thirst-quest/p086/extraction_log.txt 2>&1
