#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p090
for f in paper.txt before.phext citing036.txt citing084.txt; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p090-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p090-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p090-paper.txt ~/p090-before.phext ~/p090-citing036.txt ~/p090-citing084.txt
echo "=== CENSUS ==="; $BIN census ~/p090-paper.txt > ~/p090-census.txt 2> ~/p090-census.err; echo "census exit: $?"; wc -lc ~/p090-census.txt; head -3 ~/p090-census.err
echo "=== REFS ==="; $BIN refs ~/p090-paper.txt > ~/p090-refs.txt 2> ~/p090-refs.err; echo "refs exit: $?"; wc -l ~/p090-refs.txt; head -5 ~/p090-refs.txt; head -3 ~/p090-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p090-paper.txt ~/p090-queue.jsonl > ~/p090-frontier.txt 2> ~/p090-frontier.err; echo "frontier exit: $?"; wc -l ~/p090-frontier.txt; cat ~/p090-frontier.txt; head -3 ~/p090-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p090-before.phext > ~/p090-arith-before.txt 2> ~/p090-arith.err; echo "arith exit: $?"; cat ~/p090-arith-before.txt; head -3 ~/p090-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p090-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
