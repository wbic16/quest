#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p069
"${SSH[@]}" 'mkdir -p p069check'
for f in p069.check paper.txt paper.html.tables.json; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p069check/$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd p069check && sha256sum paper.txt paper.html.tables.json && ~/moat-prep-build/target/release/moat-prep check p069.check; echo "check exit: $?"'
