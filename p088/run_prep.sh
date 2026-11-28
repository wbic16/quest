#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p088
for f in paper.txt before.phext citing036.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p088-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p088-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p088-paper.txt ~/p088-before.phext ~/p088-citing036.txt
echo "=== CENSUS ==="; $BIN census ~/p088-paper.txt > ~/p088-census.txt 2> ~/p088-census.err; echo "census exit: $?"; wc -lc ~/p088-census.txt; head -3 ~/p088-census.err
echo "=== REFS ==="; $BIN refs ~/p088-paper.txt > ~/p088-refs.txt 2> ~/p088-refs.err; echo "refs exit: $?"; wc -l ~/p088-refs.txt; head -5 ~/p088-refs.txt; head -3 ~/p088-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p088-paper.txt ~/p088-queue.jsonl > ~/p088-frontier.txt 2> ~/p088-frontier.err; echo "frontier exit: $?"; wc -l ~/p088-frontier.txt; cat ~/p088-frontier.txt; head -3 ~/p088-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p088-before.phext > ~/p088-arith-before.txt 2> ~/p088-arith.err; echo "arith exit: $?"; cat ~/p088-arith-before.txt; head -3 ~/p088-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p088-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
