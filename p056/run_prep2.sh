#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p056-dola.txt' < dola.txt; then echo "txt transferred (attempt $attempt)"; break; fi
  echo "attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep
$BIN refs ~/p056-dola.txt > ~/p056-refs.txt; echo "refs exit: $?"; wc -l ~/p056-refs.txt; head -30 ~/p056-refs.txt
echo "=== FRONTIER ==="
$BIN frontier paper ~/p056-dola.txt ~/p056-queue.jsonl > ~/p056-frontier.txt; echo "frontier exit: $?"; wc -l ~/p056-frontier.txt
echo "=== ARITH BEFORE ==="
$BIN arith ~/p056-before.phext > ~/p056-arith-before.txt; echo "arith exit: $?"; cat ~/p056-arith-before.txt
cp ~/p056-dola.html.tables.json ~/p056-tables.json 2>/dev/null; wc -c ~/p056-tables.json'
