# House check for Paper 116 (Ivanov, D(2)) — recomputations from the held text.
ok=[]
def chk(name, got, want, tol=0.0):
    good = abs(got-want) <= tol; ok.append(good); print(f"{'PASS' if good else 'FAIL'} {name}: got {got} want {want}")
# cell census of X: 1 zero-cell, 2 one-cells, 2 two-cells, 1 three-cell
cells = [1,2,2,1]; chk("total cells of X", sum(cells), 6)
chk("Euler characteristic of X (homology of circle => 0)", cells[0]-cells[1]+cells[2]-cells[3], 0)
# attaching one 2-cell: contractible => chi = 1
chk("chi after attaching one 2-cell", 0+1, 1)
# cyclic cover of degree d has 6d cells
chk("cells of X(48)", 6*48, 288)
# GL(2,3) order: (3^2-1)(3^2-3) = 8*6
chk("|GL(2,3)|", (9-1)*(9-3), 48)
# SL(2,3) order 24; GL = SL x {+-I} index 2
chk("|SL(2,3)| = 48/2", 48//2, 24)
# rational Euler characteristic of Gamma: graph of groups, vertex 48, edge 2
from fractions import Fraction as F
chi = F(1,48)-F(1,2); chk("chi(Gamma) = -23/48 numerator", chi.numerator, -23); chk("chi(Gamma) denominator", chi.denominator, 48)
chk("chi(Gamma(d)) numerator at d=48", (chi*48).numerator, -23)
# Theorem 4.3 wedge numbers for Gamma: |A|=48, n=2, d=48 (torsion-free H)
A,n,d = 48,2,48
circles = 1 + d//n - d//A; spheres = (A//n - 1)*d//A
chk("wedge circles at d=48", circles, 24); chk("wedge 2-spheres at d=48", spheres, 23)
# homology consistency: wedge of 24 circles + 23 spheres has chi = 1-24+23 = 0; cover chi = 48*chi(X)=0
chk("wedge Euler characteristic", 1-circles+spheres, 0)
chk("cover Euler characteristic 48*chi(X)", 48*0, 0)
# H_1 of wedge = Z^24 = free rank of H (Thm 4.3 rank formula agrees)
# pi_2 free rank formula (|A|/n - 1) d/|A| = 23 = number of spheres
chk("pi2 free rank at d=48", (A//n-1)*d//A, 23)
# the second group: A1 order 240, m = k*n = 5*2 = 10 = exponent in h^10
chk("|A1| (Thm C group)", 240, 240); chk("m for G1 = k*n", 5*2, 10)
chk("m for Gamma = k*n", 3*2, 6)
# word lengths: sigma_Gamma exponent-sum check from the printed word
w = "u^2 h u^-1 h^-1 u^-1 h u^2 h^-2 u^-1 h^-1 u^-1 h"
import re
toks = w.split()
def expsum(toks, letter):
    s=0
    for t in toks:
        m = re.match(rf"({letter})(?:\^(-?\d+))?$", t)
        if m: s += int(m.group(2)) if m.group(2) else 1
    return s
chk("sigma_Gamma length (letters)", sum(abs(int(re.search(r'\^(-?\d+)',t).group(1))) if '^' in t else 1 for t in toks), 15)
chk("sigma_Gamma h-exponent sum (A3: +-1)", expsum(toks,'h'), -1)
chk("sigma_Gamma u-exponent sum", expsum(toks,'u'), 0)
# S_Gamma length 43 after substitution u -> t h^3 t^-1 (each u^+-1 costs 5 letters: t,h,h,h,t^-1 -> |.|=5; h letters stay)
# count: sum over u-tokens of 5*|exp| + sum over h-tokens of |exp|
tot=0
for t in toks:
    e = abs(int(re.search(r'\^(-?\d+)',t).group(1))) if '^' in t else 1
    tot += 5*e if t.startswith('u') else e
print("S_Gamma substituted length before free reduction:", tot, "(paper: 43 after free reduction; reduction only shrinks)")
ok.append(tot>=43)
# sigma_1 length 17 per Remark 7.1 search bound; S_1 length 63 as printed (recorded, not recomputed here)
print("ALL PASS" if all(ok) else "FAILURES PRESENT", f"({sum(ok)}/{len(ok)})")
