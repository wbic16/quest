#!/bin/bash
cd ~/rh-artifact/x/lean
echo "=== local RiemannHypothesis definitions? ==="
grep -rn "def RiemannHypothesis\|abbrev RiemannHypothesis\|RiemannHypothesis : Prop\|RiemannHypothesis :=" src/ | head
echo "=== sorry / admit counts (word-boundary) ==="
grep -rlw "sorry" src/ --include="*.lean" | wc -l
grep -rnw "sorry" src/ --include="*.lean" | head -10
grep -rnw "admit" src/ --include="*.lean" | head -5
echo "=== axiom declarations ==="
grep -rn "^axiom \|^  axiom " src/ --include="*.lean" | head -10
echo "=== native_decide count ==="
grep -rl "native_decide" src/ --include="*.lean" | wc -l
echo "=== phext mentions ==="
grep -rli "phext" src/ | head -3
echo "=== MainTheoremsAll ==="
find src -path "*Supplements/Kernels/MainTheoremsAll*"
wc -l src/Supplements/Kernels/MainTheoremsAll.lean 2>/dev/null
cat src/Supplements/Kernels/MainTheoremsAll.lean 2>/dev/null | head -80
echo "=== toolchains available ==="
ls ~/.elan/toolchains/ 2>/dev/null; which lean lake elan; lean --version 2>/dev/null
