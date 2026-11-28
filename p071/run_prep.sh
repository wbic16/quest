#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p071
for f in paper.txt before.phext paper.html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p071-$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p071-queue.jsonl' < ../network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/p071-paper.txt ~/p071-before.phext ~/p071-paper.html
echo "=== CENSUS ==="; $BIN census ~/p071-paper.txt > ~/p071-census.txt 2> ~/p071-census.err; echo "census exit: $?"; wc -lc ~/p071-census.txt; head -3 ~/p071-census.err
echo "=== REFS ==="; $BIN refs ~/p071-paper.txt > ~/p071-refs.txt 2> ~/p071-refs.err; echo "refs exit: $?"; wc -l ~/p071-refs.txt; head -5 ~/p071-refs.txt; head -3 ~/p071-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/p071-paper.txt ~/p071-queue.jsonl > ~/p071-frontier.txt 2> ~/p071-frontier.err; echo "frontier exit: $?"; wc -l ~/p071-frontier.txt; cat ~/p071-frontier.txt; head -3 ~/p071-frontier.err
echo "=== ARITH BEFORE ==="; $BIN arith ~/p071-before.phext > ~/p071-arith-before.txt 2> ~/p071-arith.err; echo "arith exit: $?"; cat ~/p071-arith-before.txt; head -3 ~/p071-arith.err
echo "=== CENSUS HTML (tables) ==="; $BIN census ~/p071-paper.html > ~/p071-census-html.txt 2> ~/p071-census-html.err; echo "census-html exit: $?"; grep -E "tables|bytes" ~/p071-census-html.txt | head; ls -la ~/p071-paper.html.tables.json 2>/dev/null; head -3 ~/p071-census-html.err'
for f in census refs frontier arith-before census-html; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/p071-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p071-paper.html.tables.json" > paper.html.tables.json 2>/dev/null && [ -s paper.html.tables.json ]; then echo "tables pulled (attempt $attempt)"; break; fi
  echo "tables pull attempt $attempt failed"; sleep 4
done
