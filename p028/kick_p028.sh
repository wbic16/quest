#!/bin/bash
ls -la ~/RegistryData.lean ~/run_p028_remote.sh ~/splice_registry.py
grep -c "id :=" ~/RegistryData.lean
bash ~/run_p028_remote.sh
