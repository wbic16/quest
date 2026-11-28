#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > /home/wbic16/p068-before.phext" < /home/hatch/workspace/thirst-quest/p068/before.phext; then echo "before transferred (attempt $attempt)"; break; fi
  sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > /home/wbic16/p068-post068.phext" < /home/hatch/workspace/thirst-quest/p068/post068.phext; then echo "post068 transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'BIN=$(ls ~/tluf-solver-build/target/release/tluf-solver ~/tluf-solver-build/target/debug/tluf-solver 2>/dev/null | head -1); echo "binary: $BIN"; sha256sum ~/p068-before.phext ~/p068-post068.phext; echo "=== CHECK ==="; "$BIN" check ~/p068-post068.phext; echo "check exit: $?"; echo "=== PRESERVE (paper filing) ==="; "$BIN" preserve ~/p068-before.phext ~/p068-post068.phext; echo "preserve exit: $?"; echo "=== ARITH BEFORE ==="; ~/moat-prep-build/target/release/moat-prep arith ~/p068-before.phext; echo "=== ARITH AFTER ==="; ~/moat-prep-build/target/release/moat-prep arith ~/p068-post068.phext'
