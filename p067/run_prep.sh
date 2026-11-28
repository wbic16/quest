#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p067
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p067-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p067-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p067-paper.txt ~/p067-before.phext
echo "=== CENSUS ==="; $BIN census ~/p067-paper.txt > ~/p067-census.txt 2> ~/p067-census.err; echo "census exit: $?"; wc -lc ~/p067-census.txt; cat ~/p067-census.txt; head -3 ~/p067-census.err
echo "=== REFS ==="; $BIN refs ~/p067-paper.txt > ~/p067-refs.txt 2> ~/p067-refs.err; echo "refs exit: $?"; wc -l ~/p067-refs.txt; head -5 ~/p067-refs.txt; head -3 ~/p067-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p067-paper.txt ~/p067-queue.jsonl > ~/p067-frontier.txt 2> ~/p067-frontier.err; echo "frontier exit: $?"; wc -l ~/p067-frontier.txt; cat ~/p067-frontier.txt; head -3 ~/p067-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p067-before.phext > ~/p067-arith-before.txt 2> ~/p067-arith.err; echo "arith exit: $?"; cat ~/p067-arith-before.txt; head -3 ~/p067-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p067-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
