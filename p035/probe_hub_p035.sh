#!/bin/bash
echo "=== HOST ==="; hostname; date; uptime
echo "=== TREES ==="; ls -d ~/research-tracker-epistemic-p021 ~/research-tracker-epistemic-p034 ~/mvo-epistemic 2>/dev/null
echo "=== SPLICE ==="; ls -la ~/splice_registry.py ~/RegistryData.lean 2>/dev/null; grep -c "id :=" ~/RegistryData.lean 2>/dev/null
echo "=== P034 LOG MARKERS (hub copy, may be stale) ==="; grep -E "BUILD_EXIT|AXIOM_EXIT|ALL_DONE" ~/p034_lake.log 2>/dev/null | tail
echo "=== LAKE RUNNING? ==="; pgrep -af "lake build" | head -3
echo "=== TOOLCHAIN ==="; cat ~/research-tracker-epistemic-p021/lean-toolchain 2>/dev/null; ls ~/.elan/bin 2>/dev/null | head -3
