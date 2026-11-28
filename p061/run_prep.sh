#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p061
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p061-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p061-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p061-paper.txt ~/p061-before.phext
echo "=== CENSUS ==="; $BIN census ~/p061-paper.txt > ~/p061-census.txt; wc -lc ~/p061-census.txt; cat ~/p061-census.txt
echo "=== REFS ==="; $BIN refs ~/p061-paper.txt > ~/p061-refs.txt; echo "refs exit: $?"; wc -l ~/p061-refs.txt; head -5 ~/p061-refs.txt
echo "=== FRONTIER ==="; $BIN frontier paper ~/p061-paper.txt ~/p061-queue.jsonl > ~/p061-frontier.txt; echo "frontier exit: $?"; wc -l ~/p061-frontier.txt; cat ~/p061-frontier.txt
echo "=== ARITH BEFORE ==="; $BIN arith ~/p061-before.phext > ~/p061-arith-before.txt; echo "arith exit: $?"; cat ~/p061-arith-before.txt
echo "=== TABLES ==="; $BIN census ~/p061-paper.txt --tables > ~/p061-tables.txt 2>/dev/null || true; wc -l ~/p061-tables.txt 2>/dev/null'
for f in census refs frontier arith-before tables; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p061-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
