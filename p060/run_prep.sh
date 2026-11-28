#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p060
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p060-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p060-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p060-paper.txt ~/p060-before.phext
echo "=== CENSUS ==="; $BIN census ~/p060-paper.txt > ~/p060-census.txt; wc -lc ~/p060-census.txt; cat ~/p060-census.txt
echo "=== REFS ==="; $BIN refs ~/p060-paper.txt > ~/p060-refs.txt; echo "refs exit: $?"; wc -l ~/p060-refs.txt; head -5 ~/p060-refs.txt
echo "=== FRONTIER ==="; $BIN frontier paper ~/p060-paper.txt ~/p060-queue.jsonl > ~/p060-frontier.txt; echo "frontier exit: $?"; wc -l ~/p060-frontier.txt; cat ~/p060-frontier.txt
echo "=== ARITH BEFORE ==="; $BIN arith ~/p060-before.phext > ~/p060-arith-before.txt; echo "arith exit: $?"; cat ~/p060-arith-before.txt
echo "=== TABLES ==="; $BIN census ~/p060-paper.txt --tables > ~/p060-tables.txt 2>/dev/null || true; wc -l ~/p060-tables.txt 2>/dev/null'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p060-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
