#!/bin/bash
set -e
OPT=(-i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p")
scp "${OPT[@]}" ~/workspace/thirst-quest/restructure-56/before.phext wbic16@100.93.140.59:/home/wbic16/r56-before.phext
scp "${OPT[@]}" ~/workspace/thirst-quest/restructure-56/after.phext wbic16@100.93.140.59:/home/wbic16/r56-after.phext
ssh "${OPT[@]}" wbic16@100.93.140.59 'ls -l ~/tluf-solver-build/target/release/tluf-solver; sha256sum ~/tluf-solver-build/target/release/tluf-solver; cd ~/tluf-solver-build 2>/dev/null && (find src SPEC.md Cargo.toml 2>/dev/null | sort | xargs sha256sum 2>/dev/null | sha256sum) || echo "node source tree not at ~/tluf-solver-build"; sha256sum ~/r56-before.phext ~/r56-after.phext; ~/tluf-solver-build/target/release/tluf-solver check ~/r56-after.phext; echo CHECK_EXIT=$?; ~/tluf-solver-build/target/release/tluf-solver preserve ~/r56-before.phext ~/r56-after.phext; echo PRESERVE_EXIT=$?'
