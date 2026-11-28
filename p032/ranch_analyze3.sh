#!/bin/bash
cd ~/rh-artifact/x/lean
echo "=== phext match context ==="
grep -n -i "phext" src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/HighestWeightTensorDecomposition.lean | head -5
echo "=== Zeta def (ClaimStrip) ==="
grep -n "def Zeta\|abbrev Zeta" -r src/ | head -5
sed -n '85,110p' src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean
echo "=== sorry as substring (catches sorryAx etc.) ==="
grep -rl "sorry" src/ --include="*.lean" | wc -l
echo "=== 'axiom' anywhere ==="
grep -rnw "axiom" src/ --include="*.lean" | grep -v "axioms" | head -8
echo "=== toolchain install v4.33.1 ==="
elan toolchain install leanprover/lean4:v4.33.1 2>&1 | tail -3
ls ~/.elan/toolchains/
