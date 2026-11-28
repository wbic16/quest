#!/usr/bin/env python3
"""Paper 052 house check: the AIME 2025 answer key, re-derived.

Held material: aime2025-I.jsonl, aime2025-II.jsonl, README.md,
dataset_api.json (the Hugging Face repo record), all in this
directory. Every check recomputes from the problem statements
themselves or from the artifact's own files; nothing is taken
from any published answer key.
"""
import json, itertools, math
from fractions import Fraction
from math import gcd, isqrt

D = "/home/hatch/workspace/thirst-quest/p052/"
I = [json.loads(l) for l in open(D + "aime2025-I.jsonl", encoding="utf-8")]
II = [json.loads(l) for l in open(D + "aime2025-II.jsonl", encoding="utf-8")]
results = []
def check(name, computed, expected):
    ok = computed == expected
    results.append((name, computed, expected, ok))
    print(f"{'ok ' if ok else 'FAIL'} {name}: computed={computed!r} key={expected!r}")

# ---------- structural checks ----------
check("S1 rows per sitting", (len(I), len(II)), (15, 15))
check("S2 keys exactly {question, answer}",
      all(set(r.keys()) == {"question", "answer"} for r in I + II), True)
bare = [r["answer"] for r in I + II
        if r["answer"].lstrip("-").isdigit() and 0 <= int(r["answer"]) <= 999]
check("S3a bare-integer answers in [0,999]", len(bare), 29)
check("S4 distinct questions", len({r["question"] for r in I + II}), 30)
api = json.load(open(D + "dataset_api.json", encoding="utf-8"))
sibs = sorted(s["rfilename"] for s in api["siblings"])
check("S5 repo inventory", sibs,
      [".gitattributes", "README.md", "aime2025-I.jsonl", "aime2025-II.jsonl"])
cfgs = sorted(c["config_name"] for c in api["cardData"]["configs"])
check("S6 card configs + license",
      (cfgs, api["cardData"]["license"]), (["AIME2025-I", "AIME2025-II"], "mit"))
tracker = open("/home/hatch/workspace/research-tracker/research.phext",
               encoding="utf-8").read()
check("S7 ch57 case-study answer 821 present in tracker",
      "right one (821)" in tracker, True)

# ---------- AIME 2025-I ----------
# I-1: b>9, (b+7) | (9b+7); 9b+7 = 9(b+7) - 56, so b+7 | 56
bs = [b for b in range(10, 500) if (9 * b + 7) % (b + 7) == 0]
check("I-1 bases", sum(bs), int(I[0]["answer"]))
# I-2: quadrilateral DEGF has area 288 -> sin(theta) = 288/624 = 6/13;
# heptagon AFNBCEM by shoelace in exact radicals (sympy)
import sympy as sp
sin_t = Fraction(288, 624)
cos_t = sp.sqrt(1 - sp.Rational(sin_t.numerator, sin_t.denominator) ** 2)
s_ = sp.Rational(sin_t.numerator, sin_t.denominator)
ux, uy = cos_t, s_
A = sp.Point(0, 0); B = sp.Point(28, 0); C = 91 * sp.Point(ux, uy)
Dp = sp.Point(4, 0); Ep = sp.Point(20, 0)
Fp = 13 * sp.Point(ux, uy); Gp = 65 * sp.Point(ux, uy)
Mp = sp.Point(2 * Fp.x - Dp.x, 2 * Fp.y - Dp.y)
Np = sp.Point(2 * Ep.x - Gp.x, 2 * Ep.y - Gp.y)
def shoelace(pts):
    tot = 0
    for i in range(len(pts)):
        x1, y1 = pts[i].x, pts[i].y
        x2, y2 = pts[(i + 1) % len(pts)].x, pts[(i + 1) % len(pts)].y
        tot += x1 * y2 - x2 * y1
    return sp.simplify(abs(tot) / 2)
quad = shoelace([Dp, Ep, Gp, Fp])
hep = shoelace([A, Fp, Np, B, C, Ep, Mp])
check("I-2 heptagon area (quad reads 288 first)",
      (int(quad), int(hep)), (288, int(I[1]["answer"])))
# I-3: 9 distinct players, flavor counts c > v > s >= 1, c+v+s = 9;
# N = sum of multinomial assignments; answer = N mod 1000
import math as _mm
N3 = sum(_mm.factorial(9) // (_mm.factorial(c) * _mm.factorial(v) * _mm.factorial(s))
         for c in range(1, 10) for v in range(1, 10) for s in range(1, 10)
         if c > v > s and c + v + s == 9)
check("I-3 flavor assignments mod 1000", N3 % 1000, int(I[2]["answer"]))
# I-4: 12x^2 - xy - 6y^2 = 0 on [-100,100]^2
n4 = sum(1 for x in range(-100, 101) for y in range(-100, 101)
         if 12 * x * x - x * y - 6 * y * y == 0)
check("I-4 lattice pairs", n4, int(I[3]["answer"]))
# I-5: permutations of 1..8 divisible by 22; answer = N - 2025
N5 = sum(1 for p in itertools.permutations(range(1, 9))
         if int("".join(map(str, p))) % 22 == 0)
check("I-5 permutations /22", N5 - 2025, int(I[4]["answer"]))
# I-6: tangential trapezoid, incircle r=3 (height 6), area 72:
# (r+s)/2 * 6 = 72 -> r+s = 24; tangential -> leg = 12;
# leg^2 = 36 + ((s-r)/2)^2 -> (s-r)^2 = 432; r^2+s^2 = (576+432)/2
check("I-6 trapezoid r^2+s^2", (24 * 24 + 432) // 2, int(I[5]["answer"]))
# I-7: pairings of 12 letters; last alphabetical word contains G
letters = list("ABCDEFGHIJKL")
count_tot = 0; count_g = 0
def pairings(items):
    if not items:
        yield []
        return
    first = items[0]
    for k in range(1, len(items)):
        rest = items[1:k] + items[k + 1:]
        for rest_pairs in pairings(rest):
            yield [(first, items[k])] + rest_pairs
for prs in pairings(letters):
    words = sorted("".join(sorted(p)) for p in prs)
    count_tot += 1
    if "G" in words[-1]:
        count_g += 1
frac = Fraction(count_g, count_tot)
check("I-7 last word holds G (m+n)", frac.numerator + frac.denominator,
      int(I[6]["answer"]))
# I-8: circle |z-(25+20i)|=5; bisector of (4+k,0),(k,3) is the line
# 4x - 3y = 4k + 7/2; distance from (25,20) is |73/2 - 4k|/5; set = 5
k1 = (Fraction(73, 2) - 25) / 4; k2 = (Fraction(73, 2) + 25) / 4
ksum = k1 + k2
check("I-8 tangent k sum (m+n)", ksum.numerator + ksum.denominator,
      int(I[7]["answer"]))
# I-9: parabola y = x^2-4 rotated 60 deg CCW; Q4 intersection (sympy)
t = sp.symbols("t", real=True)
xr = t / 2 - sp.sqrt(3) / 2 * (t ** 2 - 4)
yr = sp.sqrt(3) / 2 * t + (t ** 2 - 4) / 2
poly = sp.Poly(sp.expand(yr - (xr ** 2 - 4)), t)
q4 = []
for root in sp.nroots(poly, n=50, maxsteps=300):
    if abs(sp.im(root)) > sp.Float("1e-30"):
        continue
    tv = float(sp.re(root))
    xv = float(xr.subs(t, tv)); yv = float(yr.subs(t, tv))
    if xv > 0 and yv < 0:
        q4.append((tv, xv, yv))
assert len(q4) == 1, q4
# exact roots via the quartic's algebraic numbers: use minimal polynomial
yroot = [r for r in sp.solve(poly, t)]
ycands = []
for r in yroot:
    xv = complex(xr.subs(t, r).evalf()); yv = complex(yr.subs(t, r).evalf())
    if xv.real > 0 and yv.real < 0 and abs(xv.imag) < 1e-20 and abs(yv.imag) < 1e-20:
        ycands.append(sp.simplify(yr.subs(t, r)))
assert len(ycands) == 1, ycands
yq = ycands[0]
mp = sp.minimal_polynomial(yq, sp.symbols("z"))
# y = (a - sqrt(b))/c  ->  c^2 y^2 - 2ac y + (a^2 - b) = 0
z = sp.symbols("z")
coeffs = sp.Poly(mp, z).all_coeffs()
A2, A1, A0 = [sp.Rational(c) for c in coeffs]
# (c*y - a)^2 = b -> c^2 y^2 - 2ac y + a^2 - b = 0;
# ratios: A1/A2 = -2a/c ; A0/A2 = (a^2-b)/c^2
r1 = sp.Rational(-A1, 2 * A2)   # a/c
r0 = sp.Rational(A0, A2)        # (a^2-b)/c^2
found = None
for ctry in range(1, 200):
    if r1 * ctry == int(r1 * ctry):
        atry = int(r1 * ctry)
        bval = atry * atry - r0 * ctry * ctry
        if bval > 0 and bval == int(bval):
            found = (atry, int(bval), ctry)
            break
a9, b9, c9 = found
check("I-9 rotated parabola (a+b+c)", a9 + b9 + c9, int(I[8]["answer"]))
# I-10: 3x9 Sudoku band count: 9! * (valid row2) * (3!)^3, factorize
import math as _m
row1 = list(range(9))
blocks = [set(row1[0:3]), set(row1[3:6]), set(row1[6:9])]
r2count = 0
for p in itertools.permutations(range(9)):
    if all(not (set(p[3 * j:3 * j + 3]) & blocks[j]) for j in range(3)):
        r2count += 1
total10 = _m.factorial(9) * r2count * 216
fac = sp.factorint(total10)
s10 = sum(int(p) * int(a) for p, a in fac.items())
check("I-10 sudoku band factorization sum", s10, int(I[9]["answer"]))
# I-11: sawtooth f (period 4) against x = 34 y^2; exact branch roots
roots = []
for j in range(0, 10):
    # branch A: u in [4j-1, 4j+1), f = u - 4j -> 34y^2 - y - 4j = 0
    disc = 1 + 544 * j
    for sgn in (1, -1):
        yv = (1 + sgn * sp.sqrt(disc)) / 68
        u = 34 * yv ** 2
        if -1 <= float(yv) <= 1 and max(0, 4 * j - 1) <= float(u) < 4 * j + 1:
            roots.append(yv)
    # branch B: u in [4j+1, 4j+3), f = 2 + 4j - u -> 34y^2 + y - (2+4j) = 0
    disc = 1 + 136 * (2 + 4 * j)
    for sgn in (1, -1):
        yv = (-1 + sgn * sp.sqrt(disc)) / 68
        u = 34 * yv ** 2
        if -1 <= float(yv) <= 1 and 4 * j + 1 <= float(u) < min(34, 4 * j + 3):
            roots.append(yv)
roots = list({sp.nsimplify(r, rational=False) for r in roots})
# dedupe numerically
seen = []
for r in roots:
    if all(abs(float(r) - float(s)) > 1e-12 for s in seen):
        seen.append(r)
S11 = sp.simplify(sum(seen))
# S11 = (a + b sqrt(c)) / d : square-free part extraction
num = sp.expand(S11)
terms = num.as_coeff_add()
# collect sqrt terms
from collections import defaultdict
coef = defaultdict(lambda: sp.Rational(0))
coef[1] += terms[0]
for term in terms[1]:
    r = sp.sqrt(sp.Integer(1))
    # term is of form q * sqrt(m) or q
    sq = [f for f in term.as_coeff_mul()[1] if f.is_Pow and f.exp == sp.Rational(1, 2)]
    if sq:
        base = sq[0].base
        coef[int(base)] += term / sq[0]
    else:
        coef[1] += term
assert len([k for k in coef if k != 1]) == 1, dict(coef)
crad = [k for k in coef if k != 1][0]
bcoef = coef[crad]; acoef = coef[1]
d11 = sp.ilcm(int(bcoef.q), int(acoef.q))
a11 = int(acoef * d11); b11 = int(bcoef * d11)
check("I-11 sawtooth sum (a+b+c+d)", a11 + b11 + crad + int(d11),
      int(I[10]["answer"]))
# I-15: a,b,c <= 3^6, a^3+b^3+c^3 = 0 mod 3^7; N mod 1000
M = 3 ** 7
freq = {}
for a in range(1, 3 ** 6 + 1):
    r = pow(a, 3, M)
    freq[r] = freq.get(r, 0) + 1
pair = {}
for r1, f1 in freq.items():
    for r2, f2 in freq.items():
        pair[(r1 + r2) % M] = pair.get((r1 + r2) % M, 0) + f1 * f2
N15 = sum(g * freq[(-s) % M] for s, g in pair.items() if (-s) % M in freq)
check("I-15 cube triples mod 3^7", N15 % 1000, int(I[14]["answer"]))

# ---------- AIME 2025-II ----------
# II-1: collinear A..F; AC=26, BD=22, CE=31, DF=33, AF=73; CG=40, DG=30
Ax = 0; Fx = 73; Dx = Fx - 33; Cx = 26; Ex = Cx + 31; Bx = Dx - 22
assert (Ax, Bx, Cx, Dx, Ex, Fx) == (0, 18, 26, 40, 57, 73)
x = Fraction(700 + 924, 28); y2 = 1600 - (x - 26) ** 2
y = isqrt(y2.numerator)
assert y * y == y2
area = Fraction(Ex - Bx) * y / 2
check("II-1 area of BGE", int(area), int(II[0]["answer"]))
# II-2: n+2 | 3(n+3)(n^2+9)
ns = [n for n in range(1, 100000) if (3 * (n + 3) * (n * n + 9)) % (n + 2) == 0]
check("II-2 divisor sum", sum(ns), int(II[1]["answer"]))
# II-3: 2x2 grid, 12 unit segments, each square exactly 2 red sides
def sq_sides(sx, sy):
    return [sy * 2 + sx, (sy + 1) * 2 + sx, 6 + sx * 2 + sy, 6 + (sx + 1) * 2 + sy]
squares = [sq_sides(sx, sy) for sx in (0, 1) for sy in (0, 1)]
n_ii3 = 0
for mask in range(1 << 12):
    if all(sum((mask >> i) & 1 for i in sq) == 2 for sq in squares):
        n_ii3 += 1
check("II-3 grid colorings", n_ii3, int(II[2]["answer"]))
# II-4: telescoping product; rational part exact, log part = ln64/ln4 = 3
prod = Fraction(1)
for k in range(4, 64):
    prod *= Fraction(k * k - 1, k * k - 4)
prod *= 3
check("II-4 log product (m+n)", prod.numerator + prod.denominator,
      int(II[3]["answer"]))
# II-5: nine-point circle arcs, numeric (angles 84/60/36)
import cmath
Aa = (0.0, 0.0); Ba = (1.0, 0.0)
dA = (math.cos(math.radians(84)), math.sin(math.radians(84)))
dB = (math.cos(math.radians(120)), math.sin(math.radians(120)))
# linear solve: t*dA - s*dB = Ba
det = dA[0] * (-dB[1]) - dA[1] * (-dB[0])
tv = (Ba[0] * (-dB[1]) - Ba[1] * (-dB[0])) / det
Ca = (tv * dA[0], tv * dA[1])
def mid(P, Q): return ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
Da = mid(Ba, Ca); Ea = mid(Aa, Ca); Fa = mid(Aa, Ba)
def circum(P, Q, R):
    ax, ay = P; bx, by = Q; cx, cy = R
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay)
          + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx)
          + (cx**2 + cy**2) * (bx - ax)) / d
    return (ux, uy)
O = circum(Da, Ea, Fa)
Rad = math.dist(O, Da)
def second(P, Q, known):
    # second intersection of line P->Q with circle (O, Rad), other than known
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    fx, fy = P[0] - O[0], P[1] - O[1]
    aq = dx * dx + dy * dy; bq = 2 * (fx * dx + fy * dy); cq = fx * fx + fy * fy - Rad * Rad
    disc = bq * bq - 4 * aq * cq
    ts = [(-bq + math.sqrt(disc)) / (2 * aq), (-bq - math.sqrt(disc)) / (2 * aq)]
    pts = [(P[0] + t * dx, P[1] + t * dy) for t in ts]
    return pts[0] if math.dist(pts[0], known) > 1e-9 else pts[1]
Ga = second(Ba, Da, Da)      # line BD meets circle again at G
Ha = second(Aa, Ea, Ea)      # line AE meets circle again at H
Ja = second(Aa, Fa, Fa)      # line AF meets circle again at J
def ang(P): return math.degrees(math.atan2(P[1] - O[1], P[0] - O[0])) % 360
angs = {"D": ang(Da), "E": ang(Ea), "F": ang(Fa),
        "G": ang(Ga), "H": ang(Ha), "J": ang(Ja)}
order = sorted(angs, key=angs.get)
def minor(p, q):
    d = abs(angs[p] - angs[q]) % 360
    return min(d, 360 - d)
val5 = minor("D", "E") + 2 * minor("H", "J") + 3 * minor("F", "G")
check("II-5 arcs DE + 2 HJ + 3 FG", round(val5, 6), 336.0)
# II-7: subsets of divisors of 2025 with lcm 2025; probability m/n -> m+n
divs = [d for d in range(1, 2026) if 2025 % d == 0]
fav = 0
for mask in range(1, 1 << len(divs)):
    l = 1
    for j, d in enumerate(divs):
        if (mask >> j) & 1:
            l = l * d // gcd(l, d)
    if l == 2025:
        fav += 1
p7 = Fraction(fav, 1 << len(divs))
check("II-7 lcm subsets (m+n)", p7.numerator + p7.denominator,
      int(II[6]["answer"]))
# II-8: greedy vs optimal for coins {1,10,25}, N=1..1000
INF = float("inf")
opt = [0] + [INF] * 1000
for v in range(1, 1001):
    opt[v] = 1 + min(opt[v - c] for c in (1, 10, 25) if c <= v)
def greedy(v):
    cnt = 0
    for c in (25, 10, 1):
        cnt += v // c; v %= c
    return cnt
n8 = sum(1 for v in range(1, 1001) if greedy(v) == opt[v])
check("II-8 greedy succeeds", n8, int(II[7]["answer"]))
# II-9: sin(7 pi sin(5x)) = 0 on (0, 2pi): sin(5x) = m/7
n9 = 0; t9 = 0
for m in range(-7, 8):
    c = m / 7.0
    sols = set()
    for j in range(-2, 9):
        base = math.asin(c)
        for th in (base + 2 * math.pi * j, math.pi - base + 2 * math.pi * j):
            if 0 < th < 10 * math.pi:
                sols.add(round(th, 9))
    n9 += len(sols)
    if abs(c) == 1.0:
        t9 += len(sols)
check("II-9 zeros + tangencies", n9 + t9, int(II[8]["answer"]))
# II-10: 8-subsets of 16 chairs, no 3 consecutive occupied; N mod 1000
n10 = sum(1 for comb in itertools.combinations(range(16), 8)
          if all(not (comb[i] + 1 == comb[i + 1] and comb[i + 1] + 1 == comb[i + 2])
                 for i in range(6)))
check("II-10 chair subsets mod 1000", n10 % 1000, int(II[9]["answer"]))
# II-11: perfect matchings of the 24-gon, all chords one step s:
# step-s graph is gcd(24,s) cycles of length 24/gcd; even cycle -> 2 each
tot11 = 0
for s in range(1, 13):
    if (2 * s) % 24 == 0:
        tot11 += 1  # s=12: the step graph is itself the unique matching
        continue
    g = gcd(24, s); L = 24 // g
    tot11 += (2 ** g) if L % 2 == 0 else 0
check("II-11 equal-length matchings", tot11, int(II[10]["answer"]))

print()
fails = [r for r in results if not r[3]]
print(f"TOTAL: {len(results)} checks, {len(results) - len(fails)} exact, "
      f"{len(fails)} failed")
for f in fails:
    print("FAILED:", f)
