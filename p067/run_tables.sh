#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p067
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p067-paper.html" < paper.html; then echo "html transferred (attempt $attempt)"; break; fi
  echo "html attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep
sha256sum ~/p067-paper.html
$BIN census ~/p067-paper.html > ~/p067-census-html.txt 2> ~/p067-census-html.err; echo "census exit: $?"; grep -E "tables|bytes" ~/p067-census-html.txt | head; ls -la ~/p067-paper.html.tables.json 2>/dev/null; head -3 ~/p067-census-html.err'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p067-paper.html.tables.json" > paper.html.tables.json 2>/dev/null && [ -s paper.html.tables.json ]; then echo "tables pulled (attempt $attempt)"; break; fi
  echo "pull attempt $attempt failed"; sleep 4
done
