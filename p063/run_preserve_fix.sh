#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p063-before.phext" < /home/hatch/workspace/thirst-quest/p063/before.phext; then echo "before transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'sha256sum ~/p063-before.phext ~/p063-after.phext; BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1); echo "=== PRESERVE (true before) ==="; "$BIN" preserve ~/p063-before.phext ~/p063-after.phext; echo "preserve exit: $?"'
