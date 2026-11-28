#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p101
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p101run/after.phext" < after.phext; then echo "after transferred (attempt $attempt)"; break; fi
  echo "after attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'cd ~/p101run && sha256sum before.phext after.phext && ~/tluf-solver-build/target/release/tluf-solver check after.phext && ~/tluf-solver-build/target/release/tluf-solver preserve before.phext after.phext'
