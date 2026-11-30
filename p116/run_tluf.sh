#!/bin/bash
set -e
OPT=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
scp "${OPT[@]}" ~/workspace/thirst-quest/p116/before.phext wbic16@100.93.140.59:/home/wbic16/p116-before.phext
scp "${OPT[@]}" /home/hatch/workspace/research-tracker/research.phext wbic16@100.93.140.59:/home/wbic16/p116-after.phext
scp "${OPT[@]}" ~/workspace/thirst-quest/p116/p116.check ~/workspace/thirst-quest/p116/paper.txt wbic16@100.93.140.59:/home/wbic16/
ssh "${OPT[@]}" wbic16@100.93.140.59 'ls -l ~/tluf-solver-build/target/release/tluf-solver; sha256sum ~/tluf-solver-build/target/release/tluf-solver; sha256sum ~/p116-before.phext ~/p116-after.phext; MP=~/moat-prep-build/target/release/moat-prep; $MP check p116.check; echo HARNESS_EXIT=$?; ~/tluf-solver-build/target/release/tluf-solver check ~/p116-after.phext; echo CHECK_EXIT=$?; ~/tluf-solver-build/target/release/tluf-solver preserve ~/p116-before.phext ~/p116-after.phext; echo PRESERVE_EXIT=$?'
