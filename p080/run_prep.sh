#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p080
for f in paper.txt before.phext paper.html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p080-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p080-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p080-paper.txt ~/p080-before.phext ~/p080-paper.html
echo "=== CENSUS ==="; $BIN census ~/p080-paper.txt > ~/p080-census.txt 2> ~/p080-census.err; echo "census exit: $?"; wc -lc ~/p080-census.txt; head -3 ~/p080-census.err
echo "=== REFS ==="; $BIN refs ~/p080-paper.txt > ~/p080-refs.txt 2> ~/p080-refs.err; echo "refs exit: $?"; wc -l ~/p080-refs.txt; head -5 ~/p080-refs.txt; head -3 ~/p080-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p080-paper.txt ~/p080-queue.jsonl > ~/p080-frontier.txt 2> ~/p080-frontier.err; echo "frontier exit: $?"; wc -l ~/p080-frontier.txt; cat ~/p080-frontier.txt; head -3 ~/p080-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p080-before.phext > ~/p080-arith-before.txt 2> ~/p080-arith.err; echo "arith exit: $?"; cat ~/p080-arith-before.txt; head -3 ~/p080-arith.err
echo "=== CENSUS HTML (tables) ==="; $BIN census ~/p080-paper.html > ~/p080-census-html.txt 2> ~/p080-census-html.err; echo "census-html exit: $?"; grep -E "tables|bytes" ~/p080-census-html.txt | head; ls -la ~/p080-paper.html.tables.json 2>/dev/null; head -3 ~/p080-census-html.err'
for f in census refs frontier arith-before census-html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p080-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p080-paper.html.tables.json" > paper.html.tables.json 2>/dev/null && [ -s paper.html.tables.json ]; then echo "tables pulled (attempt $attempt)"; break; fi
  echo "tables pull attempt $attempt failed"; sleep 4
done
