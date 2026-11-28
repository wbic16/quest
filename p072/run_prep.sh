#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p072
for f in paper.txt before.phext paper.html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p072-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p072-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p072-paper.txt ~/p072-before.phext ~/p072-paper.html
echo "=== CENSUS ==="; $BIN census ~/p072-paper.txt > ~/p072-census.txt 2> ~/p072-census.err; echo "census exit: $?"; wc -lc ~/p072-census.txt; head -3 ~/p072-census.err
echo "=== REFS ==="; $BIN refs ~/p072-paper.txt > ~/p072-refs.txt 2> ~/p072-refs.err; echo "refs exit: $?"; wc -l ~/p072-refs.txt; head -5 ~/p072-refs.txt; head -3 ~/p072-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p072-paper.txt ~/p072-queue.jsonl > ~/p072-frontier.txt 2> ~/p072-frontier.err; echo "frontier exit: $?"; wc -l ~/p072-frontier.txt; cat ~/p072-frontier.txt; head -3 ~/p072-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p072-before.phext > ~/p072-arith-before.txt 2> ~/p072-arith.err; echo "arith exit: $?"; cat ~/p072-arith-before.txt; head -3 ~/p072-arith.err
echo "=== CENSUS HTML (tables) ==="; $BIN census ~/p072-paper.html > ~/p072-census-html.txt 2> ~/p072-census-html.err; echo "census-html exit: $?"; grep -E "tables|bytes" ~/p072-census-html.txt | head; ls -la ~/p072-paper.html.tables.json 2>/dev/null; head -3 ~/p072-census-html.err'
for f in census refs frontier arith-before census-html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p072-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p072-paper.html.tables.json" > paper.html.tables.json 2>/dev/null && [ -s paper.html.tables.json ]; then echo "tables pulled (attempt $attempt)"; break; fi
  echo "tables pull attempt $attempt failed"; sleep 4
done
