#!/bin/bash
ls ~/ | grep -i "epistemic\|mvo"
echo "--- p017 dir ---"
ls ~/research-tracker-epistemic-p017 2>/dev/null | head
echo "--- p017 Mvo data ---"
grep -c "id :=" ~/research-tracker-epistemic-p017/Mvo/RegistryData.lean 2>/dev/null
grep -n "sha256" ~/research-tracker-epistemic-p017/Mvo/RegistryData.lean 2>/dev/null | head -3
echo "--- mvo-epistemic ---"
ls ~/mvo-epistemic 2>/dev/null | head
grep -c "id :=" ~/mvo-epistemic/Mvo/RegistryData.lean 2>/dev/null
echo "--- elan ---"
ls ~/.elan/bin 2>/dev/null | head -3
