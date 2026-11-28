#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p073
for f in paper.txt before.phext paper.html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p073-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p073-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p073-paper.txt ~/p073-before.phext ~/p073-paper.html
echo "=== CENSUS ==="; $BIN census ~/p073-paper.txt > ~/p073-census.txt 2> ~/p073-census.err; echo "census exit: $?"; wc -lc ~/p073-census.txt; head -3 ~/p073-census.err
echo "=== REFS ==="; $BIN refs ~/p073-paper.txt > ~/p073-refs.txt 2> ~/p073-refs.err; echo "refs exit: $?"; wc -l ~/p073-refs.txt; head -5 ~/p073-refs.txt; head -3 ~/p073-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p073-paper.txt ~/p073-queue.jsonl > ~/p073-frontier.txt 2> ~/p073-frontier.err; echo "frontier exit: $?"; wc -l ~/p073-frontier.txt; cat ~/p073-frontier.txt; head -3 ~/p073-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p073-before.phext > ~/p073-arith-before.txt 2> ~/p073-arith.err; echo "arith exit: $?"; cat ~/p073-arith-before.txt; head -3 ~/p073-arith.err
echo "=== CENSUS HTML (tables) ==="; $BIN census ~/p073-paper.html > ~/p073-census-html.txt 2> ~/p073-census-html.err; echo "census-html exit: $?"; grep -E "tables|bytes" ~/p073-census-html.txt | head; ls -la ~/p073-paper.html.tables.json 2>/dev/null; head -3 ~/p073-census-html.err'
for f in census refs frontier arith-before census-html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p073-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p073-paper.html.tables.json" > paper.html.tables.json 2>/dev/null && [ -s paper.html.tables.json ]; then echo "tables pulled (attempt $attempt)"; break; fi
  echo "tables pull attempt $attempt failed"; sleep 4
done
