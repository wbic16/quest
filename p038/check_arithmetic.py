#!/usr/bin/env python3
"""Paper 038 house check: internal arithmetic consistency of
'Decoding Looped Transformers Better for (Almost) Free'
(arXiv:2610.02185v1). Every value below is transcribed from the
paper's own tables and text; the check recomputes the printed
deltas, means, ranges and counts from the printed cells. It
verifies the paper's internal arithmetic only -- the benchmark
numbers themselves stand attributed, not re-run."""
import sys

fails = []
worst = [0.0, ""]

def chk(name, got, want, tol=0.015):
    d = abs(got - want)
    if d > worst[0]:
        worst[0], worst[1] = d, name
    if d > tol:
        fails.append(f"{name}: recomputed {got:.4f} vs printed {want} (off {d:.4f})")

def mean(xs):
    return sum(xs) / len(xs)

# --- Table 1(a): Ouro-Thinking reasoning. cells: (base, guided, printed delta)
t1a = {
    ("1.4B", "fixed", "p1"): [(50.83, 56.88, 6.05), (38.96, 46.25, 7.29), (61.27, 63.75, 2.48)],
    ("1.4B", "fixed", "p10"): [(80.33, 84.82, 4.49), (68.09, 69.23, 1.14), (76.69, 78.66, 1.97)],
    ("1.4B", "adaptive", "p1"): [(50.83, 59.17, 8.34), (38.96, 47.08, 8.12), (61.27, 63.48, 2.21)],
    ("1.4B", "adaptive", "p10"): [(80.33, 88.19, 7.86), (68.09, 70.30, 2.21), (76.69, 78.99, 2.30)],
    ("2.6B", "fixed", "p1"): [(61.88, 70.62, 8.74), (49.58, 58.33, 8.75), (64.05, 66.66, 2.61)],
    ("2.6B", "fixed", "p10"): [(82.65, 88.33, 5.68), (75.95, 81.21, 5.26), (78.22, 79.52, 1.30)],
    ("2.6B", "adaptive", "p1"): [(61.88, 73.33, 11.45), (49.58, 56.88, 7.30), (64.05, 67.29, 3.24)],
    ("2.6B", "adaptive", "p10"): [(82.65, 88.33, 5.68), (75.95, 79.53, 3.58), (78.22, 80.08, 1.86)],
}
printed_means = {("1.4B", "fixed", "p1"): 5.27, ("1.4B", "fixed", "p10"): 2.53,
                 ("1.4B", "adaptive", "p1"): 6.22, ("1.4B", "adaptive", "p10"): 4.12,
                 ("2.6B", "fixed", "p1"): 6.70, ("2.6B", "fixed", "p10"): 4.08,
                 ("2.6B", "adaptive", "p1"): 7.33, ("2.6B", "adaptive", "p10"): 3.71}
for k, cells in t1a.items():
    ds = []
    for i, (b, g, pd_) in enumerate(cells):
        chk(f"T1a {k} cell{i}", g - b, pd_)
        ds.append(g - b)
    chk(f"T1a {k} mean", mean(ds), printed_means[k])
# Section 4.1's stated ranges: p1 gains 5.27..7.33, p10 gains 2.53..4.12
chk("S4.1 p1 range lo", min(printed_means[k] for k in printed_means if k[2] == "p1"), 5.27)
chk("S4.1 p1 range hi", max(printed_means[k] for k in printed_means if k[2] == "p1"), 7.33)
chk("S4.1 p10 range lo", min(printed_means[k] for k in printed_means if k[2] == "p10"), 2.53)
chk("S4.1 p10 range hi", max(printed_means[k] for k in printed_means if k[2] == "p10"), 4.12)
# Conclusion: 'five to seven points' at the per-model grain
chk("Concl 1.4B model mean", mean([5.27, 6.22]), 5.75, tol=0.01)
chk("Concl 2.6B model mean", mean([6.70, 7.33]), 7.02, tol=0.01)

# --- Table 1(b): code generation, four columns, printed mean deltas
t1b = {
    "Ouro-1.4B fixed": ([69.51, 65.85, 73.28, 61.11], [71.95, 66.46, 72.75, 60.05], 0.37),
    "Ouro-1.4B adaptive": ([69.51, 65.85, 73.28, 61.11], [72.56, 67.07, 74.07, 61.11], 1.27),
    "Ouro-2.6B fixed": ([75.61, 70.12, 77.78, 64.02], [77.44, 71.34, 78.31, 64.81], 1.09),
    "Ouro-2.6B adaptive": ([75.61, 70.12, 77.78, 64.02], [79.88, 72.56, 79.10, 66.14], 2.54),
    "Huginn R32 fixed": ([23.17, 20.12, 42.06, 32.54], [27.44, 23.78, 44.97, 37.57], 3.97),
    "Huginn R32 adaptive": ([23.17, 20.12, 42.06, 32.54], [28.66, 24.39, 41.27, 33.86], 2.57),
    "Huginn R16 fixed": ([20.12, 17.68, 40.74, 32.01], [26.83, 20.73, 41.01, 34.13], 3.04),
    "Huginn R16 adaptive": ([20.12, 17.68, 40.74, 32.01], [28.05, 25.61, 39.68, 32.80], 3.90),
    "Looped-Qwen3 fixed": ([79.88, 71.95, 66.14, 56.08], [79.27, 71.34, 70.11, 58.99], 1.42),
    "Looped-Qwen3 adaptive": ([79.88, 71.95, 66.14, 56.08], [80.49, 73.78, 67.99, 57.41], 1.41),
}
for k, (base, guided, pm) in t1b.items():
    chk(f"T1b {k} mean", mean([g - b for b, g in zip(base, guided)]), pm)

# --- Table 3(b): LoopCD-Hidden code generation, printed cell deltas + means
t3b = {
    "R32": ([22.56, 19.51, 40.74, 33.07], [31.71, 29.27, 41.27, 34.13], [9.15, 9.76, 0.53, 1.06], 5.13),
    "R16": ([21.95, 18.29, 41.53, 33.07], [28.05, 23.78, 42.86, 35.19], [6.10, 5.49, 1.33, 2.12], 3.76),
}
for k, (base, guided, pds, pm) in t3b.items():
    for i, (b, g, pd_) in enumerate(zip(base, guided, pds)):
        chk(f"T3b {k} cell{i}", g - b, pd_)
    chk(f"T3b {k} mean", mean([g - b for b, g in zip(base, guided)]), pm)

# --- Table A9: half-depth FLOP fractions vs printed 'Removed %'.
# Fractions print at 2 decimals, removals at 1: a pair is consistent
# iff some exact value rounds to both printings, i.e. the gap between
# (1-frac)*100 and the printed removal is at most 0.5 (the fraction's
# rounding grain, x100) + 0.05 (the removal's own grain) = 0.55.
a9 = [(0.54, 46.0), (0.52, 48.2), (0.78, 22.5), (0.73, 27.3), (0.61, 39.2), (0.76, 23.6)]
for i, (frac, removed) in enumerate(a9):
    chk(f"A9 row{i}", (1 - frac) * 100, removed, tol=0.55)
chk("A9 removed min vs abstract", min(r for _, r in a9), 22.5)
chk("A9 removed max vs abstract", max(r for _, r in a9), 48.2)
chk("A9 frac min vs S4.3", min(f for f, _ in a9), 0.52)
chk("A9 frac max vs S4.3", max(f for f, _ in a9), 0.78)

# --- Table A7: Logits FLOP multipliers from head% + coda%
a7 = [(1.92, 0.00, 1.019), (0.97, 0.00, 1.010), (0.65, 1.51, 1.022),
      (1.25, 2.90, 1.042), (5.80, 9.42, 1.152), (2.06, 9.79, 1.119),
      (5.47, 25.11, 1.306)]
for i, (h, c, m) in enumerate(a7):
    chk(f"A7 row{i}", 1 + (h + c) / 100, m, tol=0.0011)

# --- Table A6: Looped-Qwen3 reasoning means
a6 = {"fixed p1": ([64.79, 55.00, 66.52], [61.88, 54.58, 66.52], -1.11),
      "fixed p10": ([82.91, 75.68, 78.91], [86.17, 77.42, 79.60], 1.90),
      "adaptive p1": ([64.79, 55.00, 66.52], [61.04, 53.96, 66.29], -1.67),
      "adaptive p10": ([82.91, 75.68, 78.91], [86.10, 81.28, 79.65], 3.18)}
for k, (base, guided, pm) in a6.items():
    chk(f"A6 {k} mean", mean([g - b for b, g in zip(base, guided)]), pm)

# --- Table A5 / C.1 counts: GSM8K improves in 6 of 10 rows; MMLU-Pro in 9 of 10
gsm = [(75.82, 77.48, 77.86), (81.27, 82.34, 80.44), (42.91, 41.62, 43.06),
       (38.21, 39.80, 38.44), (85.29, 84.15, 84.23)]
mmlu = [(48.87, 49.14, 48.88), (56.08, 57.50, 56.99), (13.59, 14.50, 14.23),
        (13.66, 14.26, 14.18), (58.86, 58.85, 59.32)]
g_up = sum(1 for b, f, a in gsm for v in (f, a) if v > b)
m_up = sum(1 for b, f, a in mmlu for v in (f, a) if v > b)
chk("C.1 GSM8K improving rows", g_up, 6, tol=0)
chk("C.1 MMLU-Pro improving rows", m_up, 9, tol=0)
# the one MMLU-Pro decline: Looped-Qwen3 fixed, 58.85 vs 58.86 = -0.01
chk("A5 LQ3 fixed MMLU-Pro delta", 58.85 - 58.86, -0.01, tol=0.001)

# --- Section 5.1 / Table A11: Huginn ARC-Challenge reference sweep anchors
chk("A11 k=1 disagrees (text: 51%)", 51.3, 51, tol=0.5)
chk("A11 k=16 disagrees (text: 7%)", 7.3, 7, tol=0.5)
chk("A11 k=1 gain", 3.07, 3.07, tol=0)
chk("A11 k=16 gain", 0.17, 0.17, tol=0)

print(f"checks run; worst deviation {worst[0]:.4f} at {worst[1]}")
if fails:
    print("FAILURES:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("ALL CONSISTENT within tolerance (one recorded tension: Table A5's "
      "caption claims MMLU-Pro holds or rises in every configuration, "
      "while its Looped-Qwen3 fixed cell stands -0.01 against baseline "
      "and C.1's own count says nine of ten rows improve)")
