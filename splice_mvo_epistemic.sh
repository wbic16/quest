#!/bin/bash
set -e
cp ~/RegistryData.lean ~/mvo-epistemic/RegistryData.lean
python3 ~/splice_registry.py ~/mvo-epistemic ~/RegistryData.lean
