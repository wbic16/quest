#!/bin/bash
# House check for Paper 087: stage the checkfile, the held
# texts (hash-verified against their sources) and the
# queue, then run the harness on ni-knight.
set -euo pipefail
cd ~/workspace/thirst-quest/p090
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "mkdir -p ~/p090-check"
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" p090.check wbic16@100.93.140.59:~/p090-check/p090.check
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" paper.txt wbic16@100.93.140.59:~/p090-check/p090-paper.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing036.txt wbic16@100.93.140.59:~/p090-check/p090-citing036.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" citing084.txt wbic16@100.93.140.59:~/p090-check/p090-citing084.txt
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" ../network/queue.jsonl wbic16@100.93.140.59:~/p090-check/p090-queue.jsonl
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "cd ~/p090-check && sha256sum p090-paper.txt p090-citing036.txt p090-citing084.txt p090-queue.jsonl"
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "cd ~/p090-check && ~/moat-prep-build/target/release/moat-prep check p090.check; echo CHECK_EXIT=\$?"
