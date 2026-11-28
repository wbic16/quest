#!/bin/bash
set -u
SSH=(ssh -i /home/hatch/.ssh/id_ed25519 -o IdentitiesOnly=yes
     -o "ProxyCommand=nc -X connect -x hatch-egress-proxy:3130 %h %p"
     wbic16@100.93.140.59)
cat > /tmp/probe.check <<'P'
# grammar probe - controlled arith lines
arith 1 + 2 + 100 == 103 tol 0
arith 10 + 20 + 5 == 35 tol 0
arith 1 + 2 + 3 == 6 tol 0
arith 8 + 20 + 21 + 3 == 52 tol 0
arith 4 + 22 + 24 + 4 == 54 tol 0
arith 2 * 3 + 4 == 10 tol 0
arith 100 - 20 - 5 == 75 tol 0
arith 5 + 5 == 11 tol 0
P
"${SSH[@]}" 'cat > probe.check' < /tmp/probe.check
"${SSH[@]}" './moat-prep-build/target/release/moat-prep check probe.check' 2>&1
