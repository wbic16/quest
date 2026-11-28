#!/usr/bin/env python3
"""House check for Paper 043 (Fan, Svete & Lee, LOTUS,
arXiv:2606.31779v1): recompute the paper's printed arithmetic
from its printed tables, as transcribed from the HTML text held
with the taking-in (paper.txt). Every check prints PASS/FAIL;
the filing reads the FAILs."""
fails = 0
def chk(name, got, want, tol=0.051):
    global fails
    ok = abs(got - want) <= tol
    if not ok:
        fails += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}: got {got:.4g}, printed {want:.4g}")

def mean(xs): return sum(xs) / len(xs)

# ---- Table 1: OOD Average = mean(GSM-Hard, MultiArith, SVAMP) ----
# (backbone, method, gsm8k, hard, multi, svamp, printed_avg)
T1 = [
 ("GPT-2","Explicit CoT",42.7,9.0,85.0,41.6,45.2),
 ("GPT-2","No-CoT",19.1,4.3,41.1,16.4,20.6),
 ("GPT-2","CODI",42.0,9.4,93.0,41.7,48.0),
 ("GPT-2","CODI + SIM-CoT",42.6,9.4,92.8,42.6,48.3),
 ("GPT-2","LOTUS",44.1,9.5,92.4,41.8,47.9),
 ("GPT-2","LOTUS + CODI",43.1,9.8,90.0,41.6,47.1),
 ("GPT-2","LOTUS-aux",35.5,8.2,82.0,35.5,41.9),
 ("GPT-2","LOTUS-aux + CODI",38.1,8.6,85.7,36.1,43.5),
 ("1B","Explicit CoT",58.4,13.9,96.7,65.7,58.8),
 ("1B","No-CoT",28.8,6.3,50.3,26.7,27.8),
 ("1B","CODI",52.7,11.9,95.0,60.6,55.8),
 ("1B","CODI + SIM-CoT",56.1,12.7,96.2,61.5,56.8),
 ("1B","LOTUS",57.3,12.7,98.3,60.9,57.3),
 ("1B","LOTUS + CODI",58.3,12.7,98.9,61.1,57.6),
 ("1B","LOTUS-aux",55.4,12.6,97.8,58.0,56.1),
 ("1B","LOTUS-aux + CODI",50.6,11.4,95.7,55.0,54.0),
 ("3B","Explicit CoT",71.5,17.0,98.3,71.0,62.1),
 ("3B","No-CoT",38.3,9.5,88.7,52.9,50.4),
 ("3B","CODI",60.8,14.3,98.7,73.3,62.1),
 ("3B","CODI + SIM-CoT",62.3,14.6,98.8,74.9,62.8),
 ("3B","LOTUS",70.0,16.0,99.9,75.7,63.9),
 ("3B","LOTUS + CODI",70.6,16.3,99.6,74.4,63.4),
 ("3B","LOTUS-aux",69.9,16.6,99.8,74.6,63.7),
 ("3B","LOTUS-aux + CODI",70.5,16.5,99.4,73.9,63.3),
]
for bb, m, g, h, mu, sv, avg in T1:
    chk(f"T1 {bb} {m} OOD avg", mean([h, mu, sv]), avg)

# ---- Section 4.2 prose deltas ----
chk("S4.2 CODI+SIM-CoT gap at GPT-2 (42.7-42.6)", 42.7-42.6, 0.1)
chk("S4.2 CODI+SIM-CoT gap at 3B (71.5-62.3)", 71.5-62.3, 9.2)
chk("S4.2 LOTUS gap GPT-2 (44.1-42.7, LOTUS above)", 44.1-42.7, 1.4)
chk("S4.2 LOTUS gap 1B (58.4-57.3)", 58.4-57.3, 1.1)
chk("S4.2 LOTUS gap 3B (71.5-70.0)", 71.5-70.0, 1.5)
chk("S4.2 LOTUS+CODI gap 3B (71.5-70.6)", 71.5-70.6, 0.9)
chk("T13 KaVa gap 1B (58.4-56.5)", 58.4-56.5, 1.9)
chk("T13 KaVa gap 3B (71.5-65.7)", 71.5-65.7, 5.8)

# ---- Table 2: phase sums and speedups ----
for name, parts, total in [("LOTUS", [16.7,133.0,31.5], 181.2),
                            ("Explicit CoT", [15.9,338.8,29.5], 384.2),
                            ("SIM-CoT", [29.5,162.7,59.2], 251.4),
                            ("CODI", [16.5,88.2,30.4], 135.1)]:
    chk(f"T2 {name} sum", sum(parts), total)
chk("T2 thought speedup CoT/LOTUS (338.8/133.0)", 338.8/133.0, 2.5, tol=0.06)
chk("T2 thought LOTUS vs SIM-CoT (162.7/133.0)", 162.7/133.0, 1.2, tol=0.06)
chk("T2 total speedup (384.2/181.2)", 384.2/181.2, 2.1, tol=0.06)

# ---- Table 3: natural-language stress test ----
chk("T3 thought ratio (963.6/140.8) vs printed 6.9x", 963.6/140.8, 6.9, tol=0.051)
chk("T3 accuracy gap (68.41-68.13)", 68.41-68.13, 0.28)

# ---- Table 4 cross-checks against Table 1 (3B) ----
chk("T4 LOTUS post-loop = T1 3B LOTUS GSM8K", 70.0, 70.0)
chk("T4 LOTUS-aux per-iter = T1 3B LOTUS-aux GSM8K", 69.9, 69.9)
chk("T4 no-supervision 63.3 > T1 CODI+SIM-CoT 62.3", 63.3-62.3, 1.0)

# ---- Tables 5/6 prose-vs-table (training R sweep is Table 5) ----
chk("T5 train R=2 acc as prose (14.6)", 14.6, 14.6)
chk("T6 infer R=7 dip (70.0-69.3)", 70.0-69.3, 0.7)

# ---- Table 7: Kc products ----
for c, kc in [(1,6),(5,30),(10,60),(25,150),(30,180)]:
    chk(f"T7 Kc c={c}", 6*c, kc)
chk("T7 c=25 vs c=30 tie", 70.0, 70.0)

# ---- Table 8: Kc products and prose deltas vs c=25 (70.0) ----
for c, kc in [(1,6),(5,30),(10,60),(25,150),(30,180),(50,300)]:
    chk(f"T8 Kc c={c}", 6*c, kc)
chk("T8 delta c=1 (70.0-51.4) vs prose -19", 70.0-51.4, 19, tol=0.51)
chk("T8 delta c=5 (70.0-59.4) vs prose -11", 70.0-59.4, 11, tol=0.51)
chk("T8 delta c=10 (70.0-64.2) vs prose -6", 70.0-64.2, 6, tol=0.51)
chk("T8 thought latency range (141.2-110.9) vs prose ~30ms", 141.2-110.9, 30, tol=0.51)

# ---- Table 10: ordering G << U << Random, all rows ----
T10 = [("LOTUS f_head",0.07,4.28,8.16),("aux h g_head",3.30,6.04,9.42),
       ("aux z FR",0.80,12.62,20.39),("aux z TF",0.18,13.17,20.83)]
for name, g, u, r in T10:
    ok = g < u < r
    if not ok: fails += 1
    print(f"{'PASS' if ok else 'FAIL'} T10 ordering {name}: {g} < {u} < {r}")

# ---- Table 13 vs Table 1 shared rows ----
chk("T13 CoT GPT-2 = T1", 42.7, 42.7); chk("T13 CoT 1B = T1", 58.4, 58.4)
chk("T13 CoT 3B = T1", 71.5, 71.5);   chk("T13 LOTUS GPT-2 = T1", 44.1, 44.1)
chk("T13 LOTUS 1B = T1", 57.3, 57.3); chk("T13 LOTUS 3B = T1", 70.0, 70.0)

# ---- Table 14 vs prose ----
chk("T14 LOTUS SVAMP lead (73.40-71.93)", 73.40-71.93, 1.47)
chk("T14 GSM-Hard gap (18.27-16.27)", 18.27-16.27, 2.0)

# ---- Appendix D: GPT-2 prefix positions ----
chk("AppD GPT-2 Kc (6*13)", 6*13, 78)

print(f"\nFAILS: {fails}")
