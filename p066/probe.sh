#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o StrictHostKeyChecking=accept-new
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
"${SSH[@]}" 'cd p066check && printf "{\"contract\": 1}\n{\"contract\": 1}\n" > probe_int.jsonl && printf "{\"contract\": \"1\"}\n{\"contract\": \"1\"}\n" > probe_str.jsonl && printf "jsonl-intfield probe_int.jsonl contract in [1,1] count == 2\njsonl-intfield probe_str.jsonl contract in [1,1] count == 2\n" > probe.check && ~/moat-prep-build/target/release/moat-prep check probe.check; head -c 200 task_rows_v016.jsonl'
