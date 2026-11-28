#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
D=/home/hatch/workspace/thirst-quest/restructure-51
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > r51-before.phext" < "$D/before.phext"; then echo "before transferred (attempt $attempt)"; break; fi
  sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > r51-after.phext" < "$D/after.phext"; then echo "after transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'BIN=~/tluf-solver-build/target/release/tluf-solver; echo "binary: $BIN"; sha256sum ~/r51-before.phext ~/r51-after.phext; echo "=== CHECK (restructured) ==="; "$BIN" check ~/r51-after.phext; echo "check exit: $?"; echo "=== PRESERVE (restructure) ==="; "$BIN" preserve ~/r51-before.phext ~/r51-after.phext; echo "preserve exit: $?"'
