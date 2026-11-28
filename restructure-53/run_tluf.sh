#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
D=/home/hatch/workspace/thirst-quest/restructure-53
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > r53-after.phext" < "$D/after.phext"; then echo "after transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'BIN=~/tluf-solver-build/target/release/tluf-solver; sha256sum ~/r53-before.phext ~/r53-after.phext; echo "=== CHECK (restructured) ==="; "$BIN" check ~/r53-after.phext; echo "check exit: $?"; echo "=== PRESERVE (restructure) ==="; "$BIN" preserve ~/r53-before.phext ~/r53-after.phext; echo "preserve exit: $?"'
