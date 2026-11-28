#!/bin/bash
export PATH="$HOME/.elan/bin:$PATH"
cd ~/rh-artifact/x/lean
cat > /tmp/CheckStmts.lean <<'L'
import Statements
#print RiemannZetaZerosOnLine
#print DirichletLNonvanishingRightOfHalf
#print DirichletLZerosOnLine
#print PrimitiveDirichletLZerosOnLine
#print riemannZeta
L
timeout 240 lake env lean /tmp/CheckStmts.lean 2>&1 | head -60
echo "EXIT:$?"
