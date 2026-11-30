#!/bin/bash
set -e
OPT=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
scp "${OPT[@]}" ~/workspace/thirst-quest/p115/before.phext wbic16@100.93.140.59:/home/wbic16/p115-before.phext
scp "${OPT[@]}" ~/workspace/thirst-quest/p115/after.phext wbic16@100.93.140.59:/home/wbic16/p115-after.phext
ssh "${OPT[@]}" wbic16@100.93.140.59 'ls -l ~/tluf-solver-build/target/release/tluf-solver; sha256sum ~/tluf-solver-build/target/release/tluf-solver; sha256sum ~/p115-before.phext ~/p115-after.phext; ~/tluf-solver-build/target/release/tluf-solver check ~/p115-after.phext; echo CHECK_EXIT=$?; ~/tluf-solver-build/target/release/tluf-solver preserve ~/p115-before.phext ~/p115-after.phext; echo PRESERVE_EXIT=$?'
