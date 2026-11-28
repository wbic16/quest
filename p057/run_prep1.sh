#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for f in olympiadbench.html before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p057-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p057-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN; sha256sum ~/p057-olympiadbench.html ~/p057-before.phext; echo "=== CENSUS ==="; $BIN census ~/p057-olympiadbench.html > ~/p057-census.txt; wc -lc ~/p057-census.txt; cat ~/p057-census.txt'
