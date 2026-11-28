#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p093
for f in paper.txt before.phext citing036.txt citing082.txt book-record.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p093-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p093-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p093-paper.txt ~/p093-before.phext ~/p093-citing036.txt ~/p093-citing082.txt ~/p093-book-record.txt
echo "=== CENSUS ==="; $BIN census ~/p093-paper.txt > ~/p093-census.txt 2> ~/p093-census.err; echo "census exit: $?"; wc -lc ~/p093-census.txt; head -3 ~/p093-census.err
echo "=== REFS ==="; $BIN refs ~/p093-paper.txt > ~/p093-refs.txt 2> ~/p093-refs.err; echo "refs exit: $?"; wc -l ~/p093-refs.txt; head -5 ~/p093-refs.txt; head -3 ~/p093-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p093-paper.txt ~/p093-queue.jsonl > ~/p093-frontier.txt 2> ~/p093-frontier.err; echo "frontier exit: $?"; wc -l ~/p093-frontier.txt; cat ~/p093-frontier.txt; head -3 ~/p093-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p093-before.phext > ~/p093-arith-before.txt 2> ~/p093-arith.err; echo "arith exit: $?"; cat ~/p093-arith-before.txt; head -3 ~/p093-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p093-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
