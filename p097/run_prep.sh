#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p097
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p097-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p097-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p097-paper.txt ~/p097-before.phext
echo "=== CENSUS ==="; $BIN census ~/p097-paper.txt > ~/p097-census.txt 2> ~/p097-census.err; echo "census exit: $?"; wc -lc ~/p097-census.txt; head -3 ~/p097-census.err
echo "=== REFS ==="; $BIN refs ~/p097-paper.txt > ~/p097-refs.txt 2> ~/p097-refs.err; echo "refs exit: $?"; wc -l ~/p097-refs.txt; head -5 ~/p097-refs.txt; head -3 ~/p097-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p097-paper.txt ~/p097-queue.jsonl > ~/p097-frontier.txt 2> ~/p097-frontier.err; echo "frontier exit: $?"; wc -l ~/p097-frontier.txt; cat ~/p097-frontier.txt; head -3 ~/p097-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p097-before.phext > ~/p097-arith-before.txt 2> ~/p097-arith.err; echo "arith exit: $?"; cat ~/p097-arith-before.txt; head -3 ~/p097-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p097-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
