#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p096
for f in book-record.txt before.phext citing036.txt citing082.txt citing086.txt exposition.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p096-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p096-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p096-book-record.txt ~/p096-before.phext ~/p096-citing036.txt ~/p096-citing082.txt ~/p096-citing086.txt ~/p096-exposition.txt
echo "=== CENSUS ==="; $BIN census ~/p096-book-record.txt > ~/p096-census.txt 2> ~/p096-census.err; echo "census exit: $?"; wc -lc ~/p096-census.txt; head -3 ~/p096-census.err
echo "=== REFS ==="; $BIN refs ~/p096-book-record.txt > ~/p096-refs.txt 2> ~/p096-refs.err; echo "refs exit: $?"; wc -l ~/p096-refs.txt; head -5 ~/p096-refs.txt; head -3 ~/p096-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p096-book-record.txt ~/p096-queue.jsonl > ~/p096-frontier.txt 2> ~/p096-frontier.err; echo "frontier exit: $?"; wc -l ~/p096-frontier.txt; cat ~/p096-frontier.txt; head -3 ~/p096-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p096-before.phext > ~/p096-arith-before.txt 2> ~/p096-arith.err; echo "arith exit: $?"; cat ~/p096-arith-before.txt; head -3 ~/p096-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p096-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
