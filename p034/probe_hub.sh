#!/bin/bash
echo "=== HOST ==="; hostname; date
echo "=== LOAD/SWAP ==="; uptime; free -g | head -3
echo "=== CHAIN2 SCRIPT ==="; cat ~/run_p034_chain2.sh 2>/dev/null
echo "=== P034 PROCESSES ==="; ps -eo pid,ppid,etime,time,pcpu,rss,args | grep -E "run_p034|research-tracker-epistemic-p034" | grep -v grep
echo "=== RH PROCESSES (identify, do not touch) ==="; ps -eo pid,ppid,etime,time,args | grep -E "rh-artifact" | grep -v grep | head -8
echo "=== P034 LOG TAIL ==="; tail -20 ~/p034_lake.log 2>/dev/null
echo "=== P034 LOG MARKERS ==="; grep -E "BUILD_EXIT|AXIOM_EXIT|ALL_DONE" ~/p034_lake.log 2>/dev/null
echo "=== P034 TREE ==="; ls ~/research-tracker-epistemic-p034/ 2>/dev/null; cat ~/research-tracker-epistemic-p034/lean-toolchain 2>/dev/null
echo "=== BUILT OLEANS ==="; find ~/research-tracker-epistemic-p034/.lake/build/lib -name "*.olean" 2>/dev/null | sort
echo "=== LEAN PID DETAIL ==="; for p in $(pgrep -f "research-tracker-epistemic-p034" | head -5); do echo "--- pid $p"; grep -E "VmRSS|VmSwap" /proc/$p/status 2>/dev/null; done
echo "=== REGISTRY FILES ==="; ls -la ~/RegistryData.lean ~/splice_registry.py 2>/dev/null; grep -c "" ~/RegistryData.lean 2>/dev/null
echo "=== HUB MVO TREE (stale copy) ==="; ls -d ~/mvo-epistemic 2>/dev/null
