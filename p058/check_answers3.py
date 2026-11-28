#!/usr/bin/env python3
"""House check, part 3 — II-7: rectangles in the regular dodecagon,
counted exactly in the field Q(sqrt2, sqrt3). Every line through two
vertices of the 12-gon (each such line carries a side or a diagonal);
a rectangle is two pairs of lines in perpendicular directions whose
four corners all lie in the closed dodecagon; distinct rectangles
counted by their corner sets. Field elements are 4-tuples of
Fractions (a, b, c, d) = a + b sqrt2 + c sqrt3 + d sqrt6; equality is
exact on tuples; sign is decided by 60-digit evaluation (a nonzero
tuple of this height cannot evaluate below 1e-30)."""
import json, itertools
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 60

rows = [json.loads(l) for l in open('aime2024.jsonl')]
KEY = int(rows[21]['answer'])          # II-7 is rows[15 + 6]

Z = (F(0), F(0), F(0), F(0))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def neg(a): return tuple(-x for x in a)
def sub(a, b): return add(a, neg(b))
def mul(a, b):
    # basis: 1, s2, s3, s6 with s2^2=2, s3^2=3, s6^2=6,
    # s2*s3=s6, s2*s6=2 s3, s3*s6=3 s2
    r = [F(0)] * 4
    tab = {(0, 0): (0, 1), (1, 1): (0, 2), (2, 2): (0, 3), (3, 3): (0, 6),
           (0, 1): (1, 1), (0, 2): (2, 1), (0, 3): (3, 1),
           (1, 2): (3, 1), (1, 3): (2, 2), (2, 3): (1, 3)}
    for i in range(4):
        for j in range(4):
            if a[i] and b[j]:
                k, c = tab[(min(i, j), max(i, j))]
                r[k] += c * a[i] * b[j]
    return tuple(r)
def inv(a):
    # solve mul(a, x) = 1 by rational Gaussian elimination
    import copy
    M = []
    for k in range(4):
        e = [F(0)] * 4
        e[k] = F(1)
        M.append(list(mul(a, tuple(e))) + [F(1) if k == 0 else F(0)])
    for col in range(4):
        piv = next(r for r in range(col, 4) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(4):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [v - f * w for v, w in zip(M[r], M[col])]
    return tuple(M[k][4] for k in range(4))
def _mp(fr):
    return mp.mpf(int(fr.numerator)) / mp.mpf(int(fr.denominator))
def val(a):
    return (_mp(a[0]) + _mp(a[1]) * mp.sqrt(2)
            + _mp(a[2]) * mp.sqrt(3) + _mp(a[3]) * mp.sqrt(6))
def sign(a):
    if a == Z:
        return 0
    v = val(a)
    assert abs(v) > mp.mpf(10) ** -30, a
    return 1 if v > 0 else -1
def cross(P, Q):
    return sub(mul(P[0], Q[1]), mul(P[1], Q[0]))

H = F(1, 2)
SQ3 = (F(0), F(0), F(1), F(0))
def pt(x, y): return (x, y)
# vertices of the regular 12-gon, angles 30k degrees
verts = []
for k in range(12):
    ang = k * 30
    c = {0: (F(1), F(0), F(0), F(0)), 30: (F(0), F(0), H, F(0)),
         60: (H, F(0), F(0), F(0)), 90: Z,
         120: (-H, F(0), F(0), F(0)), 150: (F(0), F(0), -H, F(0)),
         180: (F(-1), F(0), F(0), F(0)), 210: (F(0), F(0), -H, F(0)),
         240: (-H, F(0), F(0), F(0)), 270: Z,
         300: (H, F(0), F(0), F(0)), 330: (F(0), F(0), H, F(0))}[ang]
    s = {0: Z, 30: (H, F(0), F(0), F(0)), 60: (F(0), F(0), H, F(0)),
         90: (F(1), F(0), F(0), F(0)), 120: (F(0), F(0), H, F(0)),
         150: (H, F(0), F(0), F(0)), 180: Z,
         210: (-H, F(0), F(0), F(0)), 240: (F(0), F(0), -H, F(0)),
         270: (F(-1), F(0), F(0), F(0)), 300: (F(0), F(0), -H, F(0)),
         330: (-H, F(0), F(0), F(0))}[ang]
    verts.append((c, s))

# unit direction vectors for angles m*15 degrees, in the field:
# cos15 = (sqrt6 + sqrt2)/4, sin15 = (sqrt6 - sqrt2)/4, etc.
def dirvec(m):
    # angle m*15 degrees; build from cos/sin of 15-degree steps using
    # the half-angle values in the field.
    c15 = (F(0), F(1, 4), F(0), F(1, 4))     # (sqrt2 + sqrt6)/4
    s15 = (F(0), F(-1, 4), F(0), F(1, 4))    # (sqrt6 - sqrt2)/4
    # rotate (1,0) by m steps of 15 degrees via repeated multiplication
    # in complex form: represent (x, y); multiply by (c15, s15).
    x, y = (F(1), F(0), F(0), F(0)), Z
    for _ in range(m % 24):
        x, y = sub(mul(x, c15), mul(y, s15)), add(mul(x, s15), mul(y, c15))
    return (x, y)

# all distinct lines through vertex pairs, keyed by direction index
# (direction angle = m*15 deg, m in 0..11 up to sign)
lines = {}
for i, j in itertools.combinations(range(12), 2):
    d = (sub(verts[j][0], verts[i][0]), sub(verts[j][1], verts[i][1]))
    # direction index by float angle (exact multiples of 15 degrees)
    ang = mp.degrees(mp.atan2(val(d[1]), val(d[0]))) % 180
    m = int(mp.nint(ang / 15)) % 12
    u = dirvec(m)
    c = cross(u, verts[i])
    lines.setdefault(m, set()).add(c)
nlines = sum(len(v) for v in lines.values())
print(f"distinct lines through vertex pairs: {nlines} "
      f"in {len(lines)} directions")

def intersect(line1, line2):
    (u, c), (v, d) = line1, line2
    det = cross(u, v)
    di = inv(det)
    x = mul(sub(mul(c, v[0]), mul(d, u[0])), di)
    y = mul(sub(mul(c, v[1]), mul(d, u[1])), di)
    return (x, y)

def inside(P):
    for k in range(12):
        A, B = verts[k], verts[(k + 1) % 12]
        e = (sub(B[0], A[0]), sub(B[1], A[1]))
        w = (sub(P[0], A[0]), sub(P[1], A[1]))
        if sign(cross(e, w)) < 0:
            return False
    return True

rects = set()
for m in range(6):
    m2 = (m + 6) % 12
    u, v = dirvec(m), dirvec(m2)
    LA = [(u, c) for c in lines[m]]
    LB = [(v, c) for c in lines[m2]]
    for a1, a2 in itertools.combinations(LA, 2):
        for b1, b2 in itertools.combinations(LB, 2):
            corners = [intersect(a1, b1), intersect(a1, b2),
                       intersect(a2, b1), intersect(a2, b2)]
            if all(inside(P) for P in corners):
                rects.add(frozenset(corners))
print(f"rectangles: {len(rects)}")
ok = len(rects) == KEY
print(f"{'PASS' if ok else 'FAIL'} II-7: got {len(rects)}, key {KEY}")
