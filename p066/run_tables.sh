#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat > p066-paper.html" < paper.html; then echo "html transferred (attempt $attempt)"; break; fi
  sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep; $BIN census ~/p066-paper.html > ~/p066-census-html.txt 2>~/p066-census-html.err; echo "census exit: $?"; ls -la ~/p066-paper.html.tables.json; head -30 ~/p066-census-html.txt'
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" "cat ~/p066-paper.html.tables.json" > paper.html.tables.json 2>/dev/null && [ -s paper.html.tables.json ]; then echo "tables pulled (attempt $attempt)"; break; fi
  sleep 4
done
