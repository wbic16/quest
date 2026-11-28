#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p062
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p062-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p062-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p062-paper.txt ~/p062-before.phext
echo "=== CENSUS ==="; $BIN census ~/p062-paper.txt > ~/p062-census.txt; wc -lc ~/p062-census.txt; cat ~/p062-census.txt
echo "=== REFS ==="; $BIN refs ~/p062-paper.txt > ~/p062-refs.txt; echo "refs exit: $?"; wc -l ~/p062-refs.txt; head -5 ~/p062-refs.txt
echo "=== FRONTIER ==="; $BIN frontier paper ~/p062-paper.txt ~/p062-queue.jsonl > ~/p062-frontier.txt; echo "frontier exit: $?"; wc -l ~/p062-frontier.txt; cat ~/p062-frontier.txt
echo "=== ARITH BEFORE ==="; $BIN arith ~/p062-before.phext > ~/p062-arith-before.txt; echo "arith exit: $?"; cat ~/p062-arith-before.txt
echo "=== TABLES ==="; $BIN census ~/p062-paper.txt --tables > ~/p062-tables.txt 2>/dev/null || true; wc -l ~/p062-tables.txt 2>/dev/null'
for f in census refs frontier arith-before tables; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p062-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
