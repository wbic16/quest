#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p088
for f in before.phext after.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p088-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'BIN=~/tluf-solver-build/target/release/tluf-solver
sha256sum ~/p088-before.phext ~/p088-after.phext
echo "=== CHECK ==="; $BIN check ~/p088-after.phext; echo "check exit: $?"
echo "=== PRESERVE ==="; $BIN preserve ~/p088-before.phext ~/p088-after.phext; echo "preserve exit: $?"' | tee tluf_run.txt
