#!/usr/bin/env python3
"""House check for Paper 039 (Tang et al., arXiv:2602.18232v1):
recompute the paper's printed arithmetic from its printed tables.
Inputs below are the values as printed in the paper's Tables 1, 2, 3.
Run by Emise 2026-11-24."""
from decimal import Decimal as D

# Table 1: Mean@8 accuracy (%), rows: model -> method -> [AIME24, AIME25, BRUMO25, HMMT25]
T1 = {
 "Qwen3-4B":  {"Base": ["73.33","63.75","61.67","42.92"], "MTI": ["72.38","66.81","67.08","40.00"], "CCD": ["77.08","67.92","65.00","46.25"]},
 "Qwen3-8B":  {"Base": ["73.75","67.91","69.58","44.58"], "MTI": ["76.67","69.46","70.00","53.33"], "CCD": ["78.75","71.67","72.50","47.92"]},
 "Qwen3-14B": {"Base": ["79.58","68.75","72.84","49.17"], "MTI": ["81.67","73.95","73.64","50.21"], "CCD": ["81.67","73.75","75.00","50.83"]},
}
gains, vs_mti = [], {"win":0,"tie":0,"loss":0}
for m, meth in T1.items():
    for i in range(4):
        g = D(meth["CCD"][i]) - D(meth["Base"][i]); gains.append(g)
        c, t = D(meth["CCD"][i]), D(meth["MTI"][i])
        vs_mti["win" if c>t else "tie" if c==t else "loss"] += 1
print("Table 1: CCD-Base gains:", [str(g) for g in gains])
print("  all 12 positive:", all(g > 0 for g in gains), "| min", min(gains), "max", max(gains))
print("  gains in [3,5]:", sum(1 for g in gains if D(3) <= g <= D(5)), "of 12; in [2.9,5]:", sum(1 for g in gains if D("2.9") <= g <= D(5)))
print("  CCD vs MTI:", vs_mti)

# Table 2: printed deltas
print("Table 2: 85.00-82.08 =", D("85.00")-D("82.08"), "(printed +2.92); 24.57-22.08 =", D("24.57")-D("22.08"), "(printed +2.49)")

# Table 3: AIME25, settings (2,5),(3,5),(3,8),(3,10) vs Base, per model size
T3 = {"4B": ("63.75", ["64.08","65.00","67.08","67.92"]),
      "8B": ("67.91", ["67.91","71.67","70.83","68.33"]),
      "14B": ("68.75", ["72.92","71.25","73.51","73.75"])}
strict = ties = 0
for m,(base, vals) in T3.items():
    for v in vals:
        if D(v) > D(base): strict += 1
        elif D(v) == D(base): ties += 1
        else: print("  BELOW BASE:", m, v, "vs", base)
print(f"Table 3: {strict} of 12 cells strictly above Base, {ties} exact tie(s), 0 below")

# Section 3.4 printed means (as printed; differences only)
print("3.4: LC-token confidence 6.673-6.355 =", D("6.673")-D("6.355"))
print("3.4: correct traces 18.98-18.89 =", D("18.98")-D("18.89"), "; incorrect 14.70-15.25 =", D("14.70")-D("15.25"))
