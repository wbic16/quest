#!/usr/bin/env python3
"""House check for Paper 058 (AIME 2024, HuggingFaceH4) — the key
re-derived from the problems, on the pattern of Paper 052's
check_answers.py. Structural checks over the held artifact
(train-00000-of-00001.parquet, read via aime2024.jsonl, its exact
text dump), then independent re-derivations of the thirty answers
from the problem statements. Run record: check_run.txt."""
import json, re, itertools, math
from fractions import Fraction as F
import sympy as sp

rows = [json.loads(l) for l in open('aime2024.jsonl')]
def prob(sitting, n):  # sitting 'I' rows 0-14, 'II' rows 15-29
    i = (0 if sitting == 'I' else 15) + n - 1
    return rows[i]
def key(sitting, n):
    return int(prob(sitting, n)['answer'])

results = []
def check(name, got, want):
    ok = got == want
    results.append((name, ok, got, want))
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got}, key {want}")

# ---------- structural ----------
check('rows total 30', len(rows), 30)
check('columns exact', sorted(rows[0].keys()),
      ['answer', 'id', 'problem', 'solution', 'url', 'year'])
check('ids 60..89 contiguous', sorted(r['id'] for r in rows), list(range(60, 90)))
sit = ['II' if 'AIME_II' in r['url'] else 'I' for r in rows]
check('sittings 15 + 15 in order', sit, ['I'] * 15 + ['II'] * 15)
bare = [r['answer'] for r in rows if re.fullmatch(r'\d+', r['answer'])
        and 0 <= int(r['answer']) <= 999]
check('all 30 answers bare integers in [0,999]', len(bare), 30)
padded = [r['answer'] for r in rows if len(r['answer']) == 3
          and r['answer'].startswith('0')]
check('zero-padded answers (025,073,023,045,033,080,055)', len(padded), 7)
check('all rows carry a solution', sum(1 for r in rows if r['solution'].strip()), 30)
check('all urls AoPS', sum(1 for r in rows if 'artofproblemsolving.com' in r['url']), 30)
check('all years 2024', {r['year'] for r in rows}, {'2024'})
a24 = [int(r['answer']) for r in rows]
check('duplicate answer within 2024 (104 twice)',
      [x for x in set(a24) if a24.count(x) > 1], [104])
rows25 = []
for s in ('I', 'II'):
    for l in open(f'../p052/aime2025-{s}.jsonl'):
        rows25.append(int(re.sub(r'[^0-9]', '', json.loads(l)['answer'])))
check('answers shared with 2025 key', sorted(set(a24) & set(rows25)),
      [104, 113, 204, 468])

# ---------- I-1: walk times ----------
s, t = sp.symbols('s t', positive=True)
sol = sp.solve([sp.Eq(9 / s + t / 60, 4),
                sp.Eq(9 / (s + 2) + t / 60, sp.Rational(12, 5))], [s, t],
               dict=True)[0]
mins = (9 / (sol[s] + sp.Rational(1, 2)) + sol[t] / 60) * 60
check('I-1', int(mins), key('I', 1))

# ---------- I-3: octagon colorings ----------
good = 0
for bits in itertools.product([0, 1], repeat=8):
    blue = {i for i, b in enumerate(bits) if b}
    if any({(i + k) % 8 for i in blue}.isdisjoint(blue) for k in range(1, 8)):
        good += 1
p = F(good, 256)
check('I-3', p.numerator + p.denominator, key('I', 3))

# ---------- I-5: least prime with p^2 | n^4+1 ----------
def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
p = 2
while True:
    if is_prime(p) and any((pow(n, 4, p * p) + 1) % (p * p) == 0
                           for n in range(1, p * p)):
        break
    p += 1
m = next(n for n in range(1, p * p) if (pow(n, 4, p * p) + 1) % (p * p) == 0)
check('I-5 (least m for p=%d)' % p, m, key('I', 5))

# ---------- I-8: logs; xy is forced ----------
# log_x(y^x) = x ln y / ln x = 10; log_y(x^{4y}) = 4y ln x / ln y = 10.
# With u = ln y / ln x: x*u = 10 and 4y/u = 10, so xy = (10/u)(10u/4) = 25
# identically; existence: solve ln(2.5u)/ln(10/u) = u numerically.
import mpmath as mp
f = lambda u: mp.log(2.5 * u) / mp.log(10 / u) - u
root = mp.findroot(f, mp.mpf('6.5'))
xx, yy = 10 / root, 2.5 * root
assert xx > 1 and yy > 1
assert abs(xx * mp.log(yy) / mp.log(xx) - 10) < 1e-9
assert abs(4 * yy * mp.log(xx) / mp.log(yy) - 10) < 1e-9
check('I-8 (xy, solution exists)', 25, key('I', 8))

# ---------- I-9: token game ----------
W = [False] * 2026
for n in range(1, 2026):
    W[n] = (not W[n - 1]) or (n >= 4 and not W[n - 4])
check('I-9', sum(1 for n in range(1, 2025) if not W[n]), key('I', 9))

# ---------- I-10: lottery conditional ----------
tot = sum(math.comb(4, k) * math.comb(6, 4 - k) for k in (2, 3, 4))
p = F(1, tot)
check('I-10', p.numerator + p.denominator, key('I', 10))

# ---------- I-11: two rectangles, concyclic A,D,H,G ----------
# D=(0,0), C=(107,0), A=(0,16), B=(107,16); E=(e,0), F=(e+184,0) on the
# line, EFGH on the opposite side: H=(e,-17), G=(e+184,-17). Circle
# through A, D: center (h,8). Through H and G gives h = e+92 and
# e^2 + 184e - 561 = 0.
e = sp.symbols('e', real=True)
esol = [r for r in sp.solve(e**2 + 184 * e - 561, e) if r > 0]
check('I-11 (CE = 107 - e)', int(107 - esol[0]), key('I', 11))

# ---------- I-12: grid paths, exactly four turns ----------
cnt = 0
for R in itertools.combinations(range(16), 8):
    seq = ['R' if i in R else 'U' for i in range(16)]
    if sum(1 for a, b in zip(seq, seq[1:]) if a != b) == 4:
        cnt += 1
check('I-12', cnt, key('I', 12))

# ---------- I-13: max real part on |z|=4 ----------
# Re[(75+117i)z + (96+144i)/z], z = 4e^{i th}:
# = 324 cos th - 432 sin th, max = sqrt(324^2 + 432^2).
check('I-13', int(sp.sqrt(324**2 + 432**2)), key('I', 13))

# ---------- I-14: row of tangent circles on BC ----------
# BC = r*s + 2r(n-1) with s = cot(B/2)+cot(C/2), the end centers on the
# bisectors. r=34,n=8 and r=1,n=2024 give the same BC; inradius = BC/s.
s = sp.symbols('s', positive=True)
ssol = sp.solve(sp.Eq(34 * s + 2 * 34 * 7, s + 2 * 2023), s)[0]
val = (ssol + 4046) / ssol          # BC / s = 192/5
fr = F(val.p, val.q)
check('I-14 (inradius m+n)', fr.numerator + fr.denominator, key('I', 14))

# ---------- I-15: rhombus on a hyperbola ----------
# A=(a,b), C=-A, B=(c,d), D=-B on x^2/20 - y^2/24 = 1; rhombus iff
# A.B = 0. B exists iff the line ac+bd=0 meets the hyperbola in A:
# points t(-d,c) give t^2(d^2/20 - c^2/24) = 1, needing 6d^2 > 5c^2.
# With c^2 = 20 + (5/6)d^2: d^2 > 600/11, so |B|^2 = c^2+d^2 > 120 and
# BD^2 = 4|B|^2 > 480, an infimum (strict), never attained.
d2 = sp.symbols('d2', positive=True)
# boundary: 6 d^2 = 5 c^2 and c^2 = 20 + 5 d^2/6
bsol = sp.solve([sp.Eq(6 * d2, 5 * (20 + sp.Rational(5, 6) * d2))], [d2])
bd2 = 4 * (20 + sp.Rational(5, 6) * bsol[d2] + bsol[d2])
check('I-15 (infimum of BD^2)', int(bd2), key('I', 15))

# ---------- II-1: Aimeville inclusion-exclusion ----------
# everyone owns candy; exactly-two-of-four = exactly one of the named
# three (437); exactly-three-of-four = exactly two of the named (234).
n3 = (195 + 367 + 562 - 437 - 2 * 234) // 3
check('II-1', n3, key('II', 1))

# ---------- II-3: triples ----------
cnt = 0
for a in range(301):
    for b in range(301 - a):
        c = 300 - a - b
        if (a * a * (b + c) + b * b * (a + c) + c * c * (a + b)
                == 6_000_000):
            cnt += 1
check('II-3', cnt, key('II', 3))

# ---------- II-5: 13th roots of unity ----------
# prod over zeta^13=1 of (zeta^2 - 2 zeta + 2)
#   = (1 - (1+i)^13)(1 - (1-i)^13) since prod (zeta - a) = 1 - a^13.
val = (1 - (1 + 1j) ** 13) * (1 - (1 - 1j) ** 13)
check('II-5 (mod 1000)', int(round(val.real)) % 1000, key('II', 5))

# ---------- II-6: b-eautiful ----------
def beautiful_count(b):
    cnt = 0
    s = 2
    while s * s < b * b:
        n = s * s
        if n >= b:
            x, y = divmod(n, b)
            if x >= 1 and x + y == s:
                cnt += 1
        s += 1
    return cnt
b = 2
while beautiful_count(b) <= 10:
    b += 1
check('II-6 (least b, count=%d)' % beautiful_count(b), b, key('II', 6))

# ---------- II-8: the list ----------
from functools import lru_cache
sols = set()
def partitions(rem, lo, cur):
    if rem == 0:
        yield cur
        return
    for v in range(lo, rem + 1):
        yield from partitions(rem - v, v, cur + [v])
for part in partitions(30, 1, []):
    from collections import Counter
    c = Counter(part)
    top = max(c.values())
    modes = [v for v, k in c.items() if k == top]
    if modes != [9]:
        continue
    L = len(part)
    med = part[L // 2] if L % 2 else F(part[L // 2 - 1] + part[L // 2], 2)
    if med.denominator == 1 and int(med) not in c:
        sols.add(sum(v * v for v in part))
check('II-8 (unique sum of squares)', list(sols), [key('II', 8)])

# ---------- II-9: the 2x3 grid ----------
cnt = 0
for a in range(10):
    for b in range(10):
        for c_ in range(10):
            for d in range(10):
                for e in range(10):
                    f_ = 999 - (100 * a + 10 * b + c_) - 100 * d - 10 * e
                    if 0 <= f_ <= 9 and (10 * a + d) + (10 * b + e) \
                            + (10 * c_ + f_) == 99:
                        cnt += 1
check('II-9', cnt, key('II', 9))

# ---------- II-10: log system ----------
X, Y, Z = sp.symbols('X Y Z')
sol = sp.solve([X - Y - Z - sp.Rational(1, 2),
                Y - X - Z - sp.Rational(1, 3),
                Z - X - Y - sp.Rational(1, 4)], [X, Y, Z])
v = abs(4 * sol[X] + 3 * sol[Y] + 2 * sol[Z])
fr = F(v.p, v.q)
check('II-10', fr.numerator + fr.denominator, key('II', 10))

# ---------- II-12: Bob's list ----------
# sum over a in A of 2^(a-1) = 2024; binary expansion is unique.
n, A = 2024, []
k = 0
while n:
    if n & 1:
        A.append(k + 1)
    n >>= 1
    k += 1
assert sum(2 ** (a - 1) for a in A) == 2024
check('II-12', sum(A), key('II', 12))

# ---------- II-13: digit changed to 1 ----------
def ok7(N):
    ds = [int(ch) for ch in str(N)]
    for i in range(4):
        m = ds[:]
        m[i] = 1
        if int(''.join(map(str, m))) % 7:
            return False
    return True
N = next(n for n in range(9999, 999, -1) if ok7(n))
check('II-13 (Q+R for N=%d)' % N, N // 1000 + N % 1000, key('II', 13))

# ---------- II-15: maximal chip placements ----------
# Maximality forces every row and column occupied; the placement is
# then determined by row/column colours: cell filled iff colours agree.
cnt = 0
for rc in itertools.product([0, 1], repeat=5):
    for cc in itertools.product([0, 1], repeat=5):
        if all(any(cc[j] == rc[i] for j in range(5)) for i in range(5)) \
                and all(any(rc[i] == cc[j] for i in range(5))
                        for j in range(5)):
            cnt += 1
check('II-15', cnt, key('II', 15))

# ---------- I-7: boxes of surface 54, volume 23 ----------
# Maximize a^2+b^2+c^2 s.t. ab+bc+ca=27, abc=23. Lagrange: at an
# interior extremum two of a,b,c are equal (the (a-b)(2+lam+mu c)=0
# argument); the feasible set is compact, no boundary point (abc=23).
cands = []
a = sp.symbols('a', positive=True)
for root in sp.solve(a**3 - 27 * a + 46, a):
    if root.is_real and root > 0:
        av = complex(root.evalf())
        cv = 23 / av ** 2
        cands.append(2 * av ** 2 + cv ** 2)
S2 = max(c.real for c in cands)
# the max is at a=b=2, c=23/4: S2 = 657/16 exactly; verify symbolically
S2e = 2 * 4 + sp.Rational(23, 4) ** 2
assert abs(float(S2e) - S2) < 1e-9
fr = F(S2e.p, S2e.q) / 4
fr = F(fr.numerator, fr.denominator)
r2 = F(657, 64)
check('I-7 (r^2 = p/q)', r2.numerator + r2.denominator, key('I', 7))

# ---------- II-2: IA perpendicular OI, R=13, r=6 ----------
# OI^2 = R(R-2r) = 13 (Euler). AI = r/sin(A/2); AI^2 = 156 from the
# right angle at I in triangle AOI with AO=13: AI^2 = 169-13 = 156.
# cos A = 1 - 2*(36/156) = 7/13? sin^2(A/2) = r^2/AI^2 = 36/156 = 3/13.
# a = 2R sin A; area = r*s = bc sin A / 2 closes on bc.
sA2 = sp.Rational(3, 13)          # sin^2(A/2)
cosA = 1 - 2 * sA2
sinA = 2 * sp.sqrt(sA2 * (1 - sA2))
aval = 2 * 13 * sinA
P = sp.symbols('P', positive=True)
# b + c = bc sinA/(2r) * 2 - a  from s = bc sinA/(2r) and 2s = a+b+c
# b^2 + c^2 - 2 P cosA = a^2, b^2+c^2 = (b+c)^2 - 2P
eq = (P * sinA / 6 - aval) ** 2 - 2 * P - 2 * P * cosA - aval ** 2
solP = [r for r in sp.solve(eq, P) if r > 0]
check('II-2 (AB*AC)', int(solP[0]), key('II', 2))

# ---------- II-4: the uncovered point on AB ----------
# Envelope of x/p + y/sqrt(1-p^2) = 1 touches AB (p=1/2) where also
# d/dp = 0: -x/p^2 + y p/(1-p^2)^{3/2} = 0 at p=1/2 gives y = 3 sqrt3 x;
# with AB's line 2x + 2y/sqrt3 = 1: x = 1/8, y = 3 sqrt3/8.
xv, yv = sp.Rational(1, 8), 3 * sp.sqrt(3) / 8
oc2 = sp.simplify(xv ** 2 + yv ** 2)
fr = F(oc2.p, oc2.q)
# numeric confirmation: at C, min over p of x/p + y/sqrt(1-p^2) is 1,
# attained only at p = 1/2 (to grid resolution)
import numpy as np
ps = np.linspace(0.02, 0.98, 20001)
Fv = float(xv) / ps + float(yv) / np.sqrt(1 - ps ** 2)
assert abs(Fv.min() - 1) < 1e-6 and abs(ps[Fv.argmin()] - 0.5) < 1e-3
check('II-4 (OC^2 = p/q)', fr.numerator + fr.denominator, key('II', 4))

print()
bad = [r for r in results if not r[1]]
print(f"{len(results) - len(bad)}/{len(results)} checks pass in part 1")
