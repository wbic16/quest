#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p064
for f in paper.txt before.phext; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p064-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p064-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p064-paper.txt ~/p064-before.phext
echo "=== CENSUS ==="; $BIN census ~/p064-paper.txt > ~/p064-census.txt 2> ~/p064-census.err; echo "census exit: $?"; wc -lc ~/p064-census.txt; cat ~/p064-census.txt; head -3 ~/p064-census.err
echo "=== REFS ==="; $BIN refs ~/p064-paper.txt > ~/p064-refs.txt 2> ~/p064-refs.err; echo "refs exit: $?"; wc -l ~/p064-refs.txt; head -5 ~/p064-refs.txt; head -3 ~/p064-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p064-paper.txt ~/p064-queue.jsonl > ~/p064-frontier.txt 2> ~/p064-frontier.err; echo "frontier exit: $?"; wc -l ~/p064-frontier.txt; cat ~/p064-frontier.txt; head -3 ~/p064-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p064-before.phext > ~/p064-arith-before.txt 2> ~/p064-arith.err; echo "arith exit: $?"; cat ~/p064-arith-before.txt; head -3 ~/p064-arith.err'
for f in census refs frontier arith-before; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p064-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
