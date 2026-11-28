#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
for attempt in 1 2 3 4 5 6; do
  if "${SSH[@]}" 'cat > p055-ouro.txt' < ouro.txt; then echo "txt transferred (attempt $attempt)"; break; fi
  echo "attempt $attempt failed"; sleep 4
done
"${SSH[@]}" 'BIN=~/moat-prep-build/target/release/moat-prep
$BIN refs ~/p055-ouro.txt > ~/p055-refs.txt; echo "refs exit: $?"; wc -l ~/p055-refs.txt; head -20 ~/p055-refs.txt
echo "=== FRONTIER ==="
$BIN frontier paper ~/p055-ouro.txt ~/p055-queue.jsonl > ~/p055-frontier.txt; echo "frontier exit: $?"; wc -l ~/p055-frontier.txt; cat ~/p055-frontier.txt
echo "=== ARITH BEFORE ==="
$BIN arith ~/p055-before.phext > ~/p055-arith-before.txt; echo "arith exit: $?"; cat ~/p055-arith-before.txt
echo "=== TABLES ==="
ls -la ~/p055-ouro.html.tables.json 2>/dev/null || ls -la *.tables.json 2>/dev/null; cp ~/p055-ouro.html.tables.json ~/p055-tables.json 2>/dev/null; wc -c ~/p055-tables.json 2>/dev/null'
