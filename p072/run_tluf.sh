#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > /home/wbic16/p072-before.phext" < /home/hatch/workspace/thirst-quest/p072/before.phext; then echo "before transferred (attempt $attempt)"; break; fi
  sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > /home/wbic16/p072-post072.phext" < /home/hatch/workspace/thirst-quest/p072/post072.phext; then echo "post072 transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1); echo "binary: $BIN"; sha256sum ~/p072-before.phext ~/p072-post072.phext; echo "=== CHECK ==="; "$BIN" check ~/p072-post072.phext; echo "check exit: $?"; echo "=== PRESERVE (paper filing) ==="; "$BIN" preserve ~/p072-before.phext ~/p072-post072.phext; echo "preserve exit: $?"; echo "=== ARITH AFTER ==="; ~/moat-prep-build/target/release/moat-prep arith ~/p072-post072.phext'
