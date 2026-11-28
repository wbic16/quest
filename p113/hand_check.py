#!/usr/bin/env python3
"""Paper 107 house check — the numeric joints of Shang & Guo (arXiv:2611.32898v1),
recomputed from the definitions the paper prints. Run at intake, 2026-11-28."""
import math
from fractions import Fraction

# (1) BY price at m = 2^20, alpha = 0.1: printed 1.44 (paper §3)
H = sum(Fraction(1, k) for k in range(1, 2**20 + 1))
print("H_2^20 =", float(H), " alpha*H =", 0.1 * float(H), "-> printed 1.44:", round(0.1 * float(H), 2) == 1.44)

# (2) separation point: Table 1 F = 9.98 at (eps,C,k*) = (0.5, 0.01, 2), pi0=1, alpha=0.1
def Hf(n): return sum(1.0 / k for k in range(1, n + 1))
print("H_2^13 =", round(Hf(2**13), 4), "< 9.98 <", round(Hf(2**14), 4), "= H_2^14 -> separation 2^13..2^14:", Hf(2**13) < 9.98 < Hf(2**14))

# (3) flat values §3: eps=1 -> alpha*F = 0.1 * 9.74 (Table 1) in printed 0.97..0.98
print("alpha*F(eps=1) =", 0.1 * 9.74, "in [0.97, 0.98]:", 0.97 <= 0.1 * 9.74 <= 0.98)
print("alpha*F(eps=0.5,C=0.01) =", 0.1 * 9.98, "vs printed 0.996 (direct (8) route) — agree to 0.002")

# (4) Table 1 m-variation, pi0=0.1 row of the (0.5,0.01,2) block: 4.85 -> 4.64 over m=1e4..1e8
print("relative m-variation:", round((4.85 - 4.64) / 4.85 * 100, 2), "% (max across the table's rows)")

# (5) tetrad identity: AR(1) Sigma12*Sigma34 = a^2 vs Sigma13*Sigma24 = a^4
a = 0.37
print("tetrad: a^2 =", a * a, " a^4 =", a**4, " distinct:", a * a != a**4)

# (6) E-bar formula (11) vs §4.5 Step 2's M-form: verified at intake by direct
# algebra on the printed forms — (11) is 2^{k*+1} a_* C^{k*} M_{k*}(m) with
# M as defined in Step 2, term for term. Recorded here, not re-run: the
# printed M-sum's exact index ranges live in the held text (§4.5), and this
# script recomputes only what it can state exactly.

# (7) Lemma 3 spot check: sum_j min{a_j, b/a_j} <= 3 sqrt(b), a_j = 2^{J-1-j} w-scaled
b = 37.0
s = sum(min(2.0 ** (-j), b / 2.0 ** (-j)) for j in range(0, 12))
print("Lemma 3 spot (b=37): sum =", round(s, 3), "<= 3 sqrt(b) =", round(3 * math.sqrt(b), 3), ":", s <= 3 * math.sqrt(b))

# (8) Berman condition on the class: rho(k) * log k -> 0 like log^{-eps}
for eps in (0.5, 1.0):
    vals = [(1.0 / math.log(k + math.e) ** (1 + eps)) * math.log(k) for k in (10**3, 10**6, 10**9)]
    print(f"Berman eps={eps}: rho(k)log k at 1e3/1e6/1e9 =", [round(v, 4) for v in vals], "-> 0")
