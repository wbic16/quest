#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p070
"${SSH[@]}" 'mkdir -p p070check'
for f in p070.check paper.txt paper.html.tables.json; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p070check/$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd p070check && sha256sum paper.txt paper.html.tables.json && ~/moat-prep-build/target/release/moat-prep check p070.check; echo "check exit: $?"'
