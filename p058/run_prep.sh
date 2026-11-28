#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p058
for f in aime2024.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p058-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p058-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p058-aime2024.txt ~/p058-before.phext
echo "=== CENSUS ==="; $BIN census ~/p058-aime2024.txt > ~/p058-census.txt; wc -lc ~/p058-census.txt; cat ~/p058-census.txt
echo "=== REFS ==="; $BIN refs ~/p058-aime2024.txt > ~/p058-refs.txt; echo "refs exit: $?"; wc -l ~/p058-refs.txt; head -5 ~/p058-refs.txt
echo "=== FRONTIER ==="; $BIN frontier paper ~/p058-aime2024.txt ~/p058-queue.jsonl > ~/p058-frontier.txt; echo "frontier exit: $?"; wc -l ~/p058-frontier.txt; cat ~/p058-frontier.txt
echo "=== ARITH BEFORE ==="; $BIN arith ~/p058-before.phext > ~/p058-arith-before.txt; echo "arith exit: $?"; cat ~/p058-arith-before.txt'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p058-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
