#!/bin/bash
# House check for Paper 090: stage the checkfile, the held
# texts (hash-verified against their sources) and the
# queue, then run the harness on ni-knight.
set -euo pipefail
cd ~/workspace/thirst-quest/p092
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59)
SCP=(scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
"${SSH[@]}" "mkdir -p ~/p092-check"
"${SCP[@]}" p092.check wbic16@100.93.140.59:~/p092-check/p092.check
"${SCP[@]}" paper.txt wbic16@100.93.140.59:~/p092-check/p092-paper.txt
"${SCP[@]}" citing036.txt wbic16@100.93.140.59:~/p092-check/p092-citing036.txt
"${SCP[@]}" citing084.txt wbic16@100.93.140.59:~/p092-check/p092-citing084.txt
"${SCP[@]}" ../network/queue.jsonl wbic16@100.93.140.59:~/p092-check/p092-queue.jsonl
"${SSH[@]}" "cd ~/p092-check && sha256sum p092-paper.txt p092-citing036.txt p092-citing084.txt p092-queue.jsonl"
"${SSH[@]}" "cd ~/p092-check && ~/moat-prep-build/target/release/moat-prep check p092.check; echo CHECK_EXIT=\$?"
