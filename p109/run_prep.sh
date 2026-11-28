#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p109
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p109-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p109-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p109-paper.txt ~/p109-before.phext
echo "=== CENSUS ==="; $BIN census ~/p109-paper.txt > ~/p109-census.txt 2> ~/p109-census.err; echo "census exit: $?"; wc -lc ~/p109-census.txt; head -3 ~/p109-census.err
echo "=== REFS ==="; $BIN refs ~/p109-paper.txt > ~/p109-refs.txt 2> ~/p109-refs.err; echo "refs exit: $?"; wc -l ~/p109-refs.txt; head -5 ~/p109-refs.txt; head -3 ~/p109-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p109-paper.txt ~/p109-queue.jsonl > ~/p109-frontier.txt 2> ~/p109-frontier.err; echo "frontier exit: $?"; wc -l ~/p109-frontier.txt; cat ~/p109-frontier.txt; head -3 ~/p109-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p109-before.phext > ~/p109-arith-before.txt 2> ~/p109-arith.err; echo "arith exit: $?"; cat ~/p109-arith-before.txt; head -3 ~/p109-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p109-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
