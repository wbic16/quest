#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p067
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p067-refs-fallback.txt" < refs_fallback.txt; then echo "refs transferred (attempt $attempt)"; break; fi
  echo "refs attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep
sha256sum ~/p067-refs-fallback.txt
echo "=== FRONTIER (fallback refs) ==="; $BIN frontier paper ~/p067-refs-fallback.txt ~/p067-queue.jsonl > ~/p067-frontier.txt 2> ~/p067-frontier.err; echo "frontier exit: $?"; cat ~/p067-frontier.txt; head -3 ~/p067-frontier.err'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p067-frontier.txt" > prep-frontier.txt 2>/dev/null && [ -s prep-frontier.txt ]; then echo "frontier pulled (attempt $attempt)"; break; fi
  echo "pull attempt $attempt failed"; sleep 4
done
