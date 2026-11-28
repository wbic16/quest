#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p066
"${SSH[@]}" 'mkdir -p p066check'
for f in p066.check paper.txt paper.html.tables.json HumanEvalPlus-v0.1.6.jsonl HumanEvalPlus-v0.1.9.jsonl task_rows_v016.jsonl task_rows_v019.jsonl task_rows_mini.jsonl; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p066check/$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd p066check && sha256sum paper.txt HumanEvalPlus-v0.1.6.jsonl HumanEvalPlus-v0.1.9.jsonl && ~/moat-prep-build/target/release/moat-prep check p066.check; echo "check exit: $?"'
