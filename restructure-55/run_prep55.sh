#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/restructure-55
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > r55-paper.txt" < ~/workspace/thirst-quest/p110/paper.txt; then echo "paper transferred (attempt $attempt)"; break; fi
  echo "paper attempt $attempt failed"; sleep 4
done
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > r55-queue.jsonl' < ~/workspace/thirst-quest/network/queue.jsonl; then echo "queue transferred (attempt $attempt)"; break; fi
  echo "queue attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; ls -la $BIN
sha256sum ~/r55-paper.txt
echo "=== REFS ==="; $BIN refs ~/r55-paper.txt > ~/r55-refs.txt 2> ~/r55-refs.err; echo "refs exit: $?"; wc -l ~/r55-refs.txt; head -5 ~/r55-refs.txt; head -3 ~/r55-refs.err
echo "=== FRONTIER ==="; $BIN frontier paper ~/r55-paper.txt ~/r55-queue.jsonl > ~/r55-frontier.txt 2> ~/r55-frontier.err; echo "frontier exit: $?"; wc -l ~/r55-frontier.txt; cat ~/r55-frontier.txt; head -3 ~/r55-frontier.err'
for f in refs frontier; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat ~/r55-$f.txt" > prep-$f.txt 2>/dev/null && [ -s prep-$f.txt ]; then echo "$f pulled (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
