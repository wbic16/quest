#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p064
for f in paper.txt p064.check paper.txt.tables.json; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p064-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd ~ && cp p064-paper.txt paper.txt && cp p064-p064.check p064.check && cp p064-paper.txt.tables.json paper.txt.tables.json && ./moat-prep-build/target/release/moat-prep check p064.check > p064-check-out.txt 2>&1; echo "check exit: $?"; cat p064-check-out.txt'
