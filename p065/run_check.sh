#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p065
"${SSH[@]}" 'mkdir -p p065check'
for f in p065.check paper.txt CITATION.bib zenodo_v040.json all_files.jsonl tasks_index.jsonl task_names.jsonl task_groups.jsonl task_dirs.jsonl backends.jsonl model_api.py task_api.py janitor.py; do
  for attempt in 1 2 3 4 5 6; do
    if "${SSH[@]}" "cat > p065check/$f" < "$f"; then echo "$f transferred (attempt $attempt)"; break; fi
    echo "$f attempt $attempt failed"; sleep 4
  done
done
"${SSH[@]}" 'cd p065check && sha256sum model_api.py task_api.py janitor.py paper.txt && ~/moat-prep-build/target/release/moat-prep check p065.check; echo "check exit: $?"'
