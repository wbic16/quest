#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p057-olympiadbench.txt' < olympiadbench.txt; then echo "txt transferred (attempt $attempt)"; break; fi
  echo "attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep
$BIN refs ~/p057-olympiadbench.txt > ~/p057-refs.txt; echo "refs exit: $?"; wc -l ~/p057-refs.txt; head -30 ~/p057-refs.txt
echo "=== FRONTIER ==="
$BIN frontier paper ~/p057-olympiadbench.txt ~/p057-queue.jsonl > ~/p057-frontier.txt; echo "frontier exit: $?"; wc -l ~/p057-frontier.txt
echo "=== ARITH BEFORE ==="
$BIN arith ~/p057-before.phext > ~/p057-arith-before.txt; echo "arith exit: $?"; cat ~/p057-arith-before.txt
cp ~/p057-olympiadbench.html.tables.json ~/p057-tables.json 2>/dev/null; wc -c ~/p057-tables.json'
