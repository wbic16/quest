#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p055-ouro.html' < ouro.html; then echo "html transferred (attempt $attempt)"; break; fi
  echo "attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p055-before.phext' < before.phext; then echo "before transferred (attempt $attempt)"; break; fi
  echo "attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p055-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN; sha256sum ~/p055-ouro.html ~/p055-before.phext; echo "=== CENSUS ==="; $BIN census ~/p055-ouro.html > ~/p055-census.txt; wc -lc ~/p055-census.txt; head -60 ~/p055-census.txt'
