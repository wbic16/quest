#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cd ~/workspace/thirst-quest/p063
"${SSH[@]}" 'cat > p063-phaseA.phext' < ~/workspace/research-tracker/research.phext
"${SSH[@]}" './moat-prep-build/target/release/moat-prep arith p063-phaseA.phext' 2>&1 | tee arith_phaseA.txt
