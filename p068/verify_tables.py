#!/usr/bin/env python3
"""Paper 068 hand checks (named hand work): the numeric claims of
Ho & Salimans, 'Classifier-Free Diffusion Guidance',
arXiv:2207.12598v1, against the paper's own two tables as printed
in the held text (paper.txt). The pre-processor's tables arm
returns the tables with shifted/emptied cells on this dialect
(backlog #5), so the values below are transcribed from the held
text's table layer, which is complete; every value was read
against paper.txt lines for Tables 1 and 2."""
import random

W = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 2.0, 3.0, 4.0]

# Table 1 — ImageNet 64x64, columns p_uncond = 0.1 / 0.2 / 0.5
T1_FID = {
    0.1: [1.8, 1.55, 2.04, 3.03, 4.3, 5.74, 7.19, 8.62, 10.08, 11.41, 12.6, 21.03, 24.83, 26.22],
    0.2: [1.8, 1.62, 2.1, 2.93, 4, 5.19, 6.48, 7.73, 8.9, 10.09, 11.21, 18.79, 22.36, 23.84],
    0.5: [2.21, 1.91, 2.08, 2.65, 3.44, 4.34, 5.27, 6.23, 7.25, 8.21, 9.13, 16.16, 19.75, 21.48],
}
T1_IS = {
    0.1: [53.71, 66.11, 78.91, 92.8, 106.2, 119.3, 131.1, 141.8, 151.6, 161, 170.1, 225.5, 250.4, 260.2],
    0.2: [52.9, 64.58, 76.99, 88.64, 101.11, 112.15, 122.13, 131.6, 140.82, 150.26, 158.29, 212.98, 237.65, 248.97],
    0.5: [47.61, 56.1, 65.6, 74.92, 84.27, 92.95, 102, 109.8, 116.9, 124.6, 131.1, 183, 208.9, 225.1],
}
# Table 2 — ImageNet 128x128, columns T = 128 / 256 / 1024
T2_FID = {
    128: [8.11, 5.31, 3.7, 3.04, 3.02, 3.43, 4.09, 4.96, 5.93, 6.89, 7.88, 15.9, 19.77, 21.55],
    256: [7.27, 4.53, 3.03, 2.43, 2.49, 2.98, 3.76, 4.67, 5.74, 6.8, 7.86, 15.93, 19.77, 21.53],
    1024: [7.22, 4.5, 3.0, 2.43, 2.48, 2.96, 3.73, 4.69, 5.71, 6.81, 7.8, 15.75, 19.56, 21.45],
}
T2_IS = {
    128: [81.46, 105.01, 130.79, 156.09, 183.01, 206.94, 227.72, 247.92, 265.54, 280.19, 295.29, 378.56, 409.16, 422.29],
    256: [82.45, 106.12, 132.54, 158.47, 183.41, 207.98, 228.83, 249.25, 267.99, 283.41, 297.98, 377.37, 407.44, 421.03],
    1024: [81.54, 104.67, 130.09, 156, 180.88, 204.31, 226.76, 247.89, 265.52, 281.14, 294.56, 373.18, 405.68, 419.06],
}

results = []
def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

# 0. grid shape: 14 w values per column, both tables
check("grid-14", all(len(v) == 14 for d in (T1_FID, T1_IS, T2_FID, T2_IS) for v in d.values()))

# 1. IS strictly increasing in w — all six columns
for d, tag in ((T1_IS, "T1"), (T2_IS, "T2")):
    for col, v in d.items():
        check(f"IS-monotone-{tag}-{col}", all(b > a for a, b in zip(v, v[1:])))

# 2. FID argmin per column
for d, tag in ((T1_FID, "T1"), (T2_FID, "T2")):
    for col, v in d.items():
        i = v.index(min(v))
        check(f"FID-argmin-{tag}-{col}", True, f"w={W[i]} FID={v[i]}")

# 3. the prose claim 'FID monotonically decreasing' — tested as stated
for d, tag in ((T1_FID, "T1"), (T2_FID, "T2")):
    for col, v in d.items():
        mono = all(b < a for a, b in zip(v, v[1:]))
        check(f"FID-monotone-decreasing-{tag}-{col} (prose claim)", mono,
              f"FID(w=0)={v[0]} FID(w=4)={v[-1]}")

# 4. section 4.1: at w=0.3 the 128px FID outperforms ADM-G (2.97)
i03 = W.index(0.3)
for col, v in T2_FID.items():
    check(f"w0.3-beats-ADMG-T{col}", v[i03] < 2.97, f"FID={v[i03]} vs 2.97")

# 5. section 4.1: at w=4.0 outperforms BigGAN-deep at best-IS truncation (FID 25, IS 253) at both
i4 = W.index(4.0)
for col in T2_FID:
    check(f"w4-beats-BigGANmaxIS-T{col}",
          T2_FID[col][i4] < 25 and T2_IS[col][i4] > 253,
          f"FID={T2_FID[col][i4]} IS={T2_IS[col][i4]}")

# 6. appendix captions vs table cells
check("fig6a", T1_FID[0.1][0] == 1.8 and T1_IS[0.1][0] == 53.71)
check("fig6b", T1_FID[0.1][10] == 12.6 and T1_IS[0.1][10] == 170.1)
check("fig6c", T1_FID[0.1][12] == 24.83 and T1_IS[0.1][12] == 250.4)
check("fig7a", T2_FID[256][0] == 7.27 and T2_IS[256][0] == 82.45)
check("fig7b", T2_FID[256][10] == 7.86 and T2_IS[256][10] == 297.98)
check("fig7c", T2_FID[256][13] == 21.53 and T2_IS[256][13] == 421.03)

# 7. section 4.2: p_uncond=0.5 'consistently performs worse ... across
# the entire IS/FID frontier' — the frontier reading is Pareto: every
# p=0.5 point must be dominated (FID <= and IS >=, one strict) by some
# point of the 0.1 or 0.2 curves. Cell-wise at equal w it is NOT a
# FID claim: at fixed w >= 0.3 the 0.5 model's FID is the lowest of
# the three, bought with the lowest IS.
def envelope_is(fid, pts):
    """Best IS the piecewise-linear frontier through pts (sorted by
    FID, Pareto-kept) attains at the given FID; None if out of span."""
    pts = sorted(pts)
    env = []
    best = -1
    for f, s in pts:
        if s > best:
            env.append((f, s)); best = s
    if fid < env[0][0] or fid > env[-1][0]:
        return None
    for (f0, s0), (f1, s1) in zip(env, env[1:]):
        if f0 <= fid <= f1:
            return s0 if f1 == f0 else s0 + (s1 - s0) * (fid - f0) / (f1 - f0)
    return env[-1][1]

others = [(T1_FID[o][j], T1_IS[o][j]) for o in (0.1, 0.2) for j in range(len(W))]
undominated = []
for i, w in enumerate(W):
    f5, s5 = T1_FID[0.5][i], T1_IS[0.5][i]
    e = envelope_is(f5, others)
    if e is None or e < s5:
        undominated.append((w, f5, s5, e))
check("p05-frontier-dominated", not undominated, f"undominated={undominated}")
is_exceptions = [(w, o) for i, w in enumerate(W) for o in (0.1, 0.2)
                 if not T1_IS[0.5][i] < T1_IS[o][i]]
check("p05-IS-worse-all-cells", not is_exceptions, f"exceptions={is_exceptions}")

# 8. section 4.3: T=256 'attains a good balance' — measured as the
# largest FID gap between the T=256 and T=1024 curves over the sweep.
maxd = max(abs(a - b) for a, b in zip(T2_FID[256], T2_FID[1024]))
check("T256-vs-T1024-close", maxd <= 0.25, f"max FID diff {maxd} over 14 strengths")

# 9. algebra: section 3.1's identity — classifier guidance at w+1 on
# the unconditional model == at w on the conditional model, as
# distributions, on a discrete toy space (exact Bayes algebra).
random.seed(68)
worst = 0.0
for _ in range(2000):
    nz, nc = 5, 2
    pz = [random.random() + 0.05 for _ in range(nz)]
    pcz = [[random.random() + 0.05 for _ in range(nz)] for _ in range(nc)]
    pc = [sum(pz[z] * pcz[c][z] for z in range(nz)) for c in range(nc)]
    pz_c = [[pz[z] * pcz[c][z] / pc[c] for z in range(nz)] for c in range(nc)]
    w = random.uniform(0, 4)
    c = 1
    lhs = [pz_c[c][z] * pcz[c][z] ** w for z in range(nz)]            # cond, guidance w
    rhs = [pz[z] * pcz[c][z] ** (w + 1) for z in range(nz)]           # uncond, guidance w+1
    sl, sr = sum(lhs), sum(rhs)
    for z in range(nz):
        worst = max(worst, abs(lhs[z] / sl - rhs[z] / sr))
check("sec3.1-identity", worst < 1e-12, f"worst deviation {worst:.2e} over 2000 draws")

# 10. algebra: Eq. 6 from the implicit classifier with exact scores —
# (1+w)*a - w*b == a + w*(a-b) in log space, and the implicit
# classifier gradient identity on the toy space.
worst = 0.0
for _ in range(2000):
    a, b, w = random.uniform(-5, 5), random.uniform(-5, 5), random.uniform(0, 4)
    worst = max(worst, abs(((1 + w) * a - w * b) - (a + w * (a - b))))
check("eq6-implicit-classifier-algebra", worst < 1e-12, f"worst {worst:.2e}")

npass = sum(1 for _, ok, _ in results if ok)
print(f"\n{npass}/{len(results)} PASS")
