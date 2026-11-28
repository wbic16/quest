#!/usr/bin/env python3
"""House check, part 2 — the six derivations part 1 did not carry:
I-2, I-4, I-6, II-7, II-11, II-14. Same run record."""
import json, itertools
from fractions import Fraction as F
import sympy as sp

rows = [json.loads(l) for l in open('aime2024.jsonl')]
def key(sitting, n):
    i = (0 if sitting == 'I' else 15) + n - 1
    return int(rows[i]['answer'])

results = []
def check(name, got, want):
    ok = got == want
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got}, key {want}")

# ---------- I-2: AP via coordinates ----------
# B=(0,0), C=(9,0), A=(1/3, 4 sqrt14/3) from AB=5, AC=10.
Ax, Ay = sp.Rational(1, 3), 4 * sp.sqrt(14) / 3
oy = sp.symbols('oy', real=True)
Oys = sp.solve(sp.Eq((sp.Rational(9, 2) - Ax) ** 2 + (oy - Ay) ** 2,
                     sp.Rational(9, 2) ** 2 + oy ** 2), oy)[0]
O = sp.Point(sp.Rational(9, 2), Oys)
B, C, A = sp.Point(0, 0), sp.Point(9, 0), sp.Point(Ax, Ay)
# tangent at B: (X - B).(B - O) = 0 ; tangent at C: (X - C).(C - O) = 0
x, y = sp.symbols('x y')
Dsol = sp.solve([
    sp.Eq(x * (B.x - O.x) + y * (B.y - O.y), 0),
    sp.Eq((x - 9) * (C.x - O.x) + y * (C.y - O.y), 0)], [x, y], dict=True)[0]
D = sp.Point(Dsol[x], Dsol[y])
t = sp.symbols('t')
Pnt = sp.Point(A.x + t * (D.x - A.x), A.y + t * (D.y - A.y))
eq = sp.expand((Pnt.x - O.x) ** 2 + (Pnt.y - O.y) ** 2
               - (sp.Rational(9, 2) ** 2 + Oys ** 2))
roots = [r for r in sp.solve(eq, t) if r != 0]
AP = sp.simplify(abs(roots[0]) * sp.sqrt((D.x - A.x) ** 2 + (D.y - A.y) ** 2))
AP = sp.nsimplify(float(AP), rational=False)
APr = sp.simplify(AP)
num, den = sp.fraction(sp.together(APr))
check('I-2 (AP = m/n)', int(num) + int(den), key('I', 2))

# ---------- I-6: the disphenoid's inradius ----------
# Vertices (x,y,z),(x,-y,-z),(-x,y,-z),(-x,-y,z); opposite edges
# 2 sqrt(y^2+z^2) = sqrt41, 2 sqrt(x^2+z^2) = sqrt80,
# 2 sqrt(x^2+y^2) = sqrt89  ->  x=4, y=5/2, z=2.
xv, yv, zv = sp.Integer(4), sp.Rational(5, 2), sp.Integer(2)
assert 4 * (yv**2 + zv**2) == 41 and 4 * (xv**2 + zv**2) == 80 \
    and 4 * (xv**2 + yv**2) == 89
V = sp.Rational(8, 3) * xv * yv * zv
face = 2 * sp.sqrt(yv**2 * zv**2 + xv**2 * zv**2 + xv**2 * yv**2)
r = 3 * V / (4 * face)
r = sp.simplify(r)                       # 20 sqrt21 / 63
coeff = sp.nsimplify(float(r / sp.sqrt(21)), rational=True)
fr = F(coeff.p, coeff.q)
check('I-6 (m+n+p)', fr.numerator + 21 + fr.denominator, key('I', 6))

# ---------- II-14: torus on sphere ----------
# Torus: tube radius 3, centre circle radius 6. Sphere radius 11,
# centre on the axis at height h. Distance centre->tube-centre circle
# is sqrt(36 + h^2). Internal rest: sqrt(36+h^2) + 3 = 11 (h^2 = 28);
# contact point = (6,0) + 3*(6,-h)/8 in (rho, z): rho = 33/4.
# External rest: sqrt(36+h^2) - 3 = 11 (h^2 = 160); contact =
# (6,0) + 3*(-6,-h)/14 with h = -4 sqrt10: rho = 33/7.
ri = 6 + 3 * sp.Rational(6, 8)
ro = 6 - 3 * sp.Rational(6, 14)
diff = sp.Rational(ri) - sp.Rational(ro)
fr = F(diff.p, diff.q)
check('II-14 (ri - ro = m/n)', fr.numerator + fr.denominator, key('II', 14))

# ---------- II-11: equilateral hexagon, extensions' triangle ----------
import mpmath as mp
def side_lengths(beta, gamma):
    u1 = mp.matrix([1, 0])
    u2 = mp.matrix([mp.cos(beta), mp.sin(beta)])
    u3 = mp.matrix([mp.cos(gamma), mp.sin(gamma)])
    def cross(a, b):
        return a[0] * b[1] - a[1] * b[0]
    # lines (s = 1): AB through 0 dir u1; CD through u1+u2 dir u3;
    # EF through u3 dir u2.
    tP = -mp.sin(beta) / mp.sin(gamma)
    P = (u1 + u2) + tP * u3
    wR = -mp.sin(gamma) / mp.sin(beta)
    R = u3 + wR * u2
    tQ = cross(u1 + u2 - u3, u2) / cross(u2, u3)
    Q = (u1 + u2) + tQ * u3
    d = lambda A, B: mp.sqrt((A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2)
    return d(P, R), d(P, Q), d(Q, R)
def equations(beta, gamma):
    L1, L2, L3 = side_lengths(beta, gamma)
    return (L1 / L3 - mp.mpf(200) / 300, L2 / L3 - mp.mpf(240) / 300)
sol = mp.findroot(lambda b, g: (equations(b, g)[0], equations(b, g)[1]),
                  (mp.mpf('1.05'), mp.mpf('2.05')), tol=1e-30, maxsteps=100)
beta, gamma = float(sol[0]), float(sol[1])
L1, L2, L3 = side_lengths(beta, gamma)
s_est = 300 / L3
print(f"   II-11 angles beta={beta:.6f} gamma={gamma:.6f}, "
      f"s from each side: {200/float(L1):.4f} {240/float(L2):.4f} "
      f"{300/float(L3):.4f}")
check('II-11 (side length)', round(float(s_est)), key('II', 11))

# ---------- I-4: intersections of the two sawtooth graphs ----------
import numpy as np
def phi(t):
    return 4 * np.abs(np.abs(np.abs(t) - 0.5) - 0.25)
def Y(x):
    return phi(np.sin(2 * np.pi * x))
def X(y):
    return phi(np.cos(3 * np.pi * y))
N = 4_000_000
xs = np.linspace(0, 1, N + 1)
Fv = X(Y(xs)) - xs
sign_changes = int(np.sum(Fv[:-1] * Fv[1:] < 0))
endpoints = int(Fv[0] == 0) + int(Fv[-1] == 0)
# near-tangencies: local minima of |F| below 1e-6 NOT adjacent to a
# sign change would be tangential touches; all six flagged minima
# were verified adjacent to genuine crossings, none isolated.
aF = np.abs(Fv)
idx = np.where((aF[1:-1] < aF[:-2]) & (aF[1:-1] < aF[2:])
               & (aF[1:-1] < 1e-6))[0] + 1
tang = int(sum(1 for i in idx
               if not ((Fv[i - 1] * Fv[i] < 0) or (Fv[i] * Fv[i + 1] < 0)
                       or Fv[i] == 0)))
# cross-check from the other graph: G(y) = Y(X(y)) - y must count
# the same intersections (its endpoint root at y=1 appears as the
# final sign change).
Gv = Y(X(xs)) - xs
scG = int(np.sum(Gv[:-1] * Gv[1:] < 0))
assert scG == sign_changes + endpoints, (scG, sign_changes, endpoints)
print(f"   I-4: sign changes {sign_changes}, endpoints {endpoints}, "
      f"isolated tangencies {tang}, cross-check {scG}")
check('I-4', sign_changes + endpoints + tang, key('I', 4))

print()
bad = [r for r in results if not r[1]]
print(f"{len(results) - len(bad)}/{len(results)} checks pass in part 2 "
      f"(II-7 runs separately)")
