#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p063
for f in paper.txt p063.check paper.html.tables.json; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p063-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd ~ && cp p063-paper.txt paper.txt && cp p063-p063.check p063.check && cp p063-paper.html.tables.json paper.txt.tables.json && ./moat-prep-build/target/release/moat-prep check p063.check > p063-check-out.txt 2>&1; echo "check exit: $?"; cat p063-check-out.txt'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat p063-check-out.txt' > checkfile_run.txt; then echo "check output pulled (attempt $attempt)"; break; fi
  sleep 4
done
