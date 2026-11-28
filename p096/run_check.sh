#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p096
"${SSH[@]}" 'mkdir -p ~/p096run'
for f in book-record.txt frontmatter.txt exposition.txt citing036.txt citing082.txt citing086.txt review.txt p096.check; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p096run/$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p096run/before.phext" < before.phext; then echo "before.phext transferred (attempt $attempt)"; break; fi
  echo "before.phext attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p096run/queue.jsonl" < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'cd ~/p096run && sha256sum book-record.txt frontmatter.txt exposition.txt citing036.txt citing082.txt citing086.txt review.txt before.phext queue.jsonl && ~/moat-prep-build/target/release/moat-prep check p096.check'
