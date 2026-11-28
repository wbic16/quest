#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p100
"${SSH[@]}" 'mkdir -p ~/p100run'
for f in paper.txt citing036.txt citing082.txt citing095.txt before.phext p100.check; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p100run/$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p100run/queue.jsonl" < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'cd ~/p100run && sha256sum paper.txt citing036.txt citing082.txt citing095.txt before.phext queue.jsonl && ~/moat-prep-build/target/release/moat-prep check p100.check'
