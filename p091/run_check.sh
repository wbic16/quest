#!/bin/bash
# House check for Paper 089: stage the checkfile, the held
# texts (hash-verified against their sources) and the
# queue, then run the harness on ni-knight.
set -euo pipefail
cd ~/workspace/thirst-quest/p091
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "mkdir -p ~/p091-check"
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" p091.check wbic16@100.93.140.59:~/p091-check/p091.check
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" paper.txt wbic16@100.93.140.59:~/p091-check/p091-paper.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing036.txt wbic16@100.93.140.59:~/p091-check/p091-citing036.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing083.txt wbic16@100.93.140.59:~/p091-check/p091-citing083.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" ../network/queue.jsonl wbic16@100.93.140.59:~/p091-check/p091-queue.jsonl
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "cd ~/p091-check && sha256sum p091-paper.txt p091-citing036.txt p091-citing083.txt p091-queue.jsonl"
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "cd ~/p091-check && ~/moat-prep-build/target/release/moat-prep check p091.check; echo CHECK_EXIT=\$?"
