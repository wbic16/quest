#!/bin/bash
echo "=== HOST ==="; hostname; date
echo "=== LOAD/SWAP ==="; uptime; free -g | head -3
echo "=== ELAN TOOLCHAINS ==="; export PATH="$HOME/.elan/bin:$PATH"; elan toolchain list 2>/dev/null; ls ~/.elan/toolchains 2>/dev/null
echo "=== LAKE RUNNING? ==="; ps -eo pid,ppid,etime,time,args | grep -E "lake|lean" | grep -v grep | head
echo "=== P033 LOG MARKERS ==="; grep -E "BUILD_EXIT|AXIOM_EXIT|ALL_DONE" ~/p033_lake.log 2>/dev/null
echo "=== MVO TREE ==="; ls ~/mvo-epistemic/ 2>/dev/null; cat ~/mvo-epistemic/lean-toolchain 2>/dev/null
echo "=== PHASE2 GUARD SCRIPT ==="; cat ~/run_p034_phase2_on_nk.sh 2>/dev/null
echo "=== NK P034 LOG? ==="; ls -la ~/p034_lake.log 2>/dev/null; tail -5 ~/p034_lake.log 2>/dev/null
echo "=== DISK ==="; df -h ~ | tail -1; du -sh ~/mvo-epistemic 2>/dev/null
