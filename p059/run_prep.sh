#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p059
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p059-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p059-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p059-paper.txt ~/p059-before.phext
echo "=== CENSUS ==="; $BIN census ~/p059-paper.txt > ~/p059-census.txt; wc -lc ~/p059-census.txt; cat ~/p059-census.txt
echo "=== REFS ==="; $BIN refs ~/p059-paper.txt > ~/p059-refs.txt; echo "refs exit: $?"; wc -l ~/p059-refs.txt; head -5 ~/p059-refs.txt
echo "=== FRONTIER ==="; $BIN frontier paper ~/p059-paper.txt ~/p059-queue.jsonl > ~/p059-frontier.txt; echo "frontier exit: $?"; wc -l ~/p059-frontier.txt; cat ~/p059-frontier.txt
echo "=== ARITH BEFORE ==="; $BIN arith ~/p059-before.phext > ~/p059-arith-before.txt; echo "arith exit: $?"; cat ~/p059-arith-before.txt
echo "=== TABLES ==="; $BIN census ~/p059-paper.txt --tables > ~/p059-tables.txt 2>/dev/null || true; wc -l ~/p059-tables.txt 2>/dev/null'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p059-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
