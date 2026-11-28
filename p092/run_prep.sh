#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p092
for f in paper.txt before.phext citing036.txt citing084.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p092-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p092-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p092-paper.txt ~/p092-before.phext ~/p092-citing036.txt ~/p092-citing084.txt
echo "=== CENSUS ==="; $BIN census ~/p092-paper.txt > ~/p092-census.txt 2> ~/p092-census.err; echo "census exit: $?"; wc -lc ~/p092-census.txt; head -3 ~/p092-census.err
echo "=== REFS ==="; $BIN refs ~/p092-paper.txt > ~/p092-refs.txt 2> ~/p092-refs.err; echo "refs exit: $?"; wc -l ~/p092-refs.txt; head -5 ~/p092-refs.txt; head -3 ~/p092-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p092-paper.txt ~/p092-queue.jsonl > ~/p092-frontier.txt 2> ~/p092-frontier.err; echo "frontier exit: $?"; wc -l ~/p092-frontier.txt; cat ~/p092-frontier.txt; head -3 ~/p092-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p092-before.phext > ~/p092-arith-before.txt 2> ~/p092-arith.err; echo "arith exit: $?"; cat ~/p092-arith-before.txt; head -3 ~/p092-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p092-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
