#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p089
for f in paper.txt before.phext citing036.txt citing083.txt citing085.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p089-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p089-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p089-paper.txt ~/p089-before.phext ~/p089-citing036.txt ~/p089-citing083.txt ~/p089-citing085.txt
echo "=== CENSUS ==="; $BIN census ~/p089-paper.txt > ~/p089-census.txt 2> ~/p089-census.err; echo "census exit: $?"; wc -lc ~/p089-census.txt; head -3 ~/p089-census.err
echo "=== REFS ==="; $BIN refs ~/p089-paper.txt > ~/p089-refs.txt 2> ~/p089-refs.err; echo "refs exit: $?"; wc -l ~/p089-refs.txt; head -5 ~/p089-refs.txt; head -3 ~/p089-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p089-paper.txt ~/p089-queue.jsonl > ~/p089-frontier.txt 2> ~/p089-frontier.err; echo "frontier exit: $?"; wc -l ~/p089-frontier.txt; cat ~/p089-frontier.txt; head -3 ~/p089-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p089-before.phext > ~/p089-arith-before.txt 2> ~/p089-arith.err; echo "arith exit: $?"; cat ~/p089-arith-before.txt; head -3 ~/p089-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p089-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
