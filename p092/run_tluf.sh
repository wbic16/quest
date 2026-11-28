#!/bin/bash
# TLUF standing proof leg for Paper 090: transfer before/
# after to ni-knight, hash-verify, run check + preserve.
set -euo pipefail
cd ~/workspace/thirst-quest/p092
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" before.phext wbic16@100.93.140.59:~/p092-tluf-before.phext
scp -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" after.phext wbic16@100.93.140.59:~/p092-tluf-after.phext
ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p" wbic16@100.93.140.59 "sha256sum ~/p092-tluf-before.phext ~/p092-tluf-after.phext && ~/tluf-solver-build/target/release/tluf-solver check ~/p092-tluf-after.phext; echo CHECK_EXIT=\$?; ~/tluf-solver-build/target/release/tluf-solver preserve ~/p092-tluf-before.phext ~/p092-tluf-after.phext; echo PRESERVE_EXIT=\$?"
