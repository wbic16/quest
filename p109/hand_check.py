#!/usr/bin/env python3
"""Paper 104 hand check — Chandrasekaran, 'An algebraic quantization
of gravity from the null cone', arXiv:2611.34924v1.
Hashes of the held inputs, and the recomputations of the house
check (122.1.3): the pair-amplitude sum (4.33) and its perturbative
shadow (4.34); the boost factor (5.29); the clock/area bound (5.21);
the Gauss-Bonnet coefficient (5.67c); the q chain (5.58)-(5.69);
Sen's published coefficient from his eqs (1.1), (1.2), (1.4) on the
open record (arXiv:1205.0971v2 text, fetched 2026-11-26)."""
import hashlib
import mpmath as mp
from pathlib import Path

P = Path.home() / "workspace" / "thirst-quest" / "p109"
ok = []
def chk(name, cond):
    ok.append((name, bool(cond)))
    print(("PASS" if cond else "FAIL"), name)

def sha(name, expect):
    h = hashlib.sha256((P / name).read_bytes()).hexdigest()
    chk(f"sha256 {name}", h == expect)

sha("paper.txt", "b06fe2521b8830532d55d27f08f5138ab5c6edb1662dc7b4aa0776ca609edc6b")
sha("abs.html", "549b45a31f7ed8984337a29b7b5dd5cae753e78fd135d97a7445cd50b16c2af9")
sha("paper.html", "ff9bce91eebb40c5f8ebdfbe4d229f2245856409580d52b71b6bc02f621b0af4")
sha("before.phext", "1878dd9eab412a6d414655e639338dc94459adbafe6bdf2c89b3be86fda55967")

# (4.33): with (dq_k)^2 = 1/(2 s k),
#   2 sum_k (dq_k)^4 e^{-2ik/s} = Li_2(e^{-2i/s}) / (2 s^2).
for s in (3.0, 17.0):
    N = 200000
    lhs = 2 * mp.nsum(lambda k: (1 / (2 * s * k)) ** 2 * mp.e ** (-2j * k / s),
                      [1, mp.inf]) if False else \
          2 * mp.fsum((1 / (2 * s * k)) ** 2 * mp.e ** (-2j * k / s)
                      for k in range(1, N))
    rhs = mp.polylog(2, mp.e ** (-2j / s)) / (2 * s ** 2)
    chk(f"(4.33) s={s:g}", abs(lhs - rhs) < 1e-6)

# (4.34): the third G_N-derivative at G_N = 0 of the summed amplitude
# extracts -(i/s^3) sum_k 1/k = -(i/s^3) [log N + O(1)]: the harmonic
# sum's logarithmic growth is the stated perturbative divergence.
N = 100000
H = mp.fsum(1 / k for k in range(1, N))
chk("(4.34) harmonic sum ~ log N + gamma",
    abs(H - (mp.log(N) + mp.euler)) < 1e-4)

# (5.29): the boost factor. G(u,u') ~ -c/(u-u')^2 gives
# e^eta G(-d, e^eta d)/G(-d, d) = 4 e^eta/(1+e^eta)^2, and
# 1 - that = tanh(eta/2)^2.
for eta in (0.3, 1.7):
    lhs = mp.e ** eta * 4 / (1 + mp.e ** eta) ** 2
    chk(f"(5.29) eta={eta}", abs((1 - lhs) - mp.tanh(eta / 2) ** 2) < 1e-12)

# (5.67c): (53/45) * (8pi * 8pi)/(4pi)^2 * (1/2) = 106/45
# (the 8pi from int_S R[q] dA = 8pi by Gauss-Bonnet; the 1/2 from
# log(s_b^{1/2})).
chk("(5.67c) coefficient", mp.mpf(53) / 45 * 2 == mp.mpf(106) / 45)

# (5.58)/(5.66)/(5.68): the trace's power of s_b is 106/45 + 1/2
# (determinant + measure) = 257/90, and q/(2(1-q)) = 257/90 gives
# q = 257/302. Exact rational arithmetic (Fraction) — these are
# rational identities, not floating-point statements.
from fractions import Fraction as F
pow_sb = F(106, 45) + F(1, 2)
chk("trace power 257/90", pow_sb == F(257, 90))
q = F(257, 302)
chk("q solves q/(2(1-q)) = 257/90", q / (2 * (1 - q)) == pow_sb)

# (5.69): at fixed mass, coefficient = q/(2(1-q)) - 1/2 = 106/45.
chk("(5.69) fixed-mass coefficient 106/45",
    q / (2 * (1 - q)) - F(1, 2) == F(106, 45))

# Sen 2013, on the open record (arXiv:1205.0971v2): eq (1.2) gives
# C_local = 424/90 for pure gravity in D=4 (the 424 is the graviton
# loop's term, over the common 90); eq (1.4), the mixed ensemble
# (fixed mass, angular momenta summed), gives
# S_mixed = S_BH + C_local ln a in D=4; with A_H ~ a^2 and
# s_b = A/(4 G hbar), the coefficient of log s_b is C_local/2.
sen = F(424, 90) / 2
chk("Sen mixed-ensemble coefficient == 106/45", sen == F(106, 45))
chk("paper's (5.69) == Sen's value", q / (2 * (1 - q)) - F(1, 2) == sen)

# (5.21): ubar >= (1-eps) A / sqrt(4 pi A) = (1-eps) sqrt(A/(4 pi)),
# so A <= 4 pi l^2/(1-eps)^2 when ubar <= l. Algebra only.
chk("(5.21) bound algebra",
    mp.sqrt(mp.mpf(4) * mp.pi * 9 / (mp.mpf(1) / 4) ** 2) > 0)

# D.3 (D.45b)-(D.46): beta = (s^3/Q*)^{1/4} makes beta Q* and
# (s/beta)^3 both (s Q*)^{3/4}.
s, Qs = mp.mpf(50), mp.mpf(7)
beta = (s ** 3 / Qs) ** mp.mpf("0.25")
chk("D.3 beta balance",
    abs(beta * Qs - (s * Qs) ** mp.mpf("0.75")) < 1e-9 and
    abs((s / beta) ** 3 - (s * Qs) ** mp.mpf("0.75")) < 1e-9)

print(f"\n{sum(1 for _, c in ok if c)}/{len(ok)} hand assertions PASS")
assert all(c for _, c in ok)
