#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p094
for f in book-record.txt before.phext citing036.txt citing086.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p094-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p094-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p094-book-record.txt ~/p094-before.phext ~/p094-citing036.txt ~/p094-citing086.txt
echo "=== CENSUS ==="; $BIN census ~/p094-book-record.txt > ~/p094-census.txt 2> ~/p094-census.err; echo "census exit: $?"; wc -lc ~/p094-census.txt; head -3 ~/p094-census.err
echo "=== REFS ==="; $BIN refs ~/p094-book-record.txt > ~/p094-refs.txt 2> ~/p094-refs.err; echo "refs exit: $?"; wc -l ~/p094-refs.txt; head -5 ~/p094-refs.txt; head -3 ~/p094-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p094-book-record.txt ~/p094-queue.jsonl > ~/p094-frontier.txt 2> ~/p094-frontier.err; echo "frontier exit: $?"; wc -l ~/p094-frontier.txt; cat ~/p094-frontier.txt; head -3 ~/p094-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p094-before.phext > ~/p094-arith-before.txt 2> ~/p094-arith.err; echo "arith exit: $?"; cat ~/p094-arith-before.txt; head -3 ~/p094-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p094-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
