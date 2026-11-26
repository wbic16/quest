#!/bin/bash
set -e
OPT=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
scp "${OPT[@]}" before.phext wbic16@100.93.140.59:/home/wbic16/p110-before.phext
scp "${OPT[@]}" /home/hatch/workspace/research-tracker/research.phext wbic16@100.93.140.59:/home/wbic16/p110-after.phext
ssh "${OPT[@]}" wbic16@100.93.140.59 'sha256sum ~/p110-before.phext ~/p110-after.phext; ~/tluf-solver-build/target/release/tluf-solver check ~/p110-after.phext; echo CHECK_EXIT=$?; ~/tluf-solver-build/target/release/tluf-solver preserve ~/p110-before.phext ~/p110-after.phext; echo PRESERVE_EXIT=$?'
