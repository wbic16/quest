#!/bin/bash
# House check for Paper 087: stage the checkfile, the held
# texts (hash-verified against their sources) and the
# queue, then run the harness on ni-knight.
set -euo pipefail
cd ~/workspace/thirst-quest/p089
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "mkdir -p ~/p089-check"
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" p089.check wbic16@100.93.140.59:~/p089-check/p089.check
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" paper.txt wbic16@100.93.140.59:~/p089-check/p089-paper.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing036.txt wbic16@100.93.140.59:~/p089-check/p089-citing036.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing083.txt wbic16@100.93.140.59:~/p089-check/p089-citing083.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing085.txt wbic16@100.93.140.59:~/p089-check/p089-citing085.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" ../network/queue.jsonl wbic16@100.93.140.59:~/p089-check/p089-queue.jsonl
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "cd ~/p089-check && sha256sum p089-paper.txt p089-citing036.txt p089-citing083.txt p089-citing085.txt p089-queue.jsonl"
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "cd ~/p089-check && ~/moat-prep-build/target/release/moat-prep check p089.check; echo CHECK_EXIT=\$?"
