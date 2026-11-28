#!/usr/bin/env python3
"""House check for Paper 048 (Geiping et al., arXiv:2502.05171v1):
recompute the paper's printed arithmetic from the held text
(paper.html / paper.txt in this directory). Values transcribed from
the held v1 text; relations asserted. Fails are the filing's
caveats, carried to 66.1.4 — a fail here is a finding, not an error
in this script."""
import math, re, sys

HERE = "/home/hatch/workspace/thirst-quest/p048/"
txt = open(HERE + "paper.txt", encoding="utf-8").read()
html = open(HERE + "paper.html", encoding="utf-8").read()

passed, failed = [], []
def check(name, cond, detail=""):
    (passed if cond else failed).append(name)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

# --- architecture arithmetic (Sections 3.2, 4.1)
check("effective depth at r=32: 2+4*32+2 == 132", 2 + 4*32 + 2 == 132)
check("text prints the unfolding '2+4r+2=132'", "2+4r+2=132" in txt.replace("​", ""))
m = re.search(r'has only <math[^>]*alttext="(\d+)"', html)
check("real layers: HTML alttext == 8 == 2+4+2", m and m.group(1) == "8" and 2+4+2 == 8,
      f"alttext={m.group(1) if m else None} (the stripped text's '88' is an extraction artifact)")
check("heads x head-dim: 55*96 == 5280 == h", 55*96 == 5280)
check("parameter split: 1.5+1.5+0.5 == 3.5B", abs(1.5+1.5+0.5 - 3.5) < 1e-9)
check("materialized params at r=32: 0.5+1.5+1.5*32 == 50.0B (abstract's '50 billion')",
      abs(0.5+1.5+1.5*32 - 50.0) < 1e-9 and "50 billion parameters" in txt)
check("vocabulary 65536 == 2^16", 65536 == 2**16)

# --- training-run arithmetic (Sections 4.1-4.2, Appendix A.2)
check("single-node AFU: 108.75/125 == 87.0%", abs(108.75/125 - 0.87) < 1e-9)
check("MFU vs nominal peak: 108.75/192 = 56.6% rounds to printed 57%",
      round(108.75/192*100) == 57, f"{108.75/192*100:.2f}%")
check("at-scale AFU low end: 52/125 = 41.6% within 1pt of printed 41%",
      abs(52/125*100 - 41) <= 1, f"{52/125*100:.1f}%")
check("at-scale AFU high end: 64/125 = 51.2% within 1pt of printed 51%",
      abs(64/125*100 - 51) <= 1, f"{64/125*100:.1f}%")
check("fleet size: 512 nodes x 8 GCDs == 4096 GPUs", 512*8 == 4096)
check("fleet total, fast segment: 4096 x 64 TFLOP/s = 262.1k ~ printed 262",
      abs(4096*64/1000 - 262) <= 1, f"{4096*64/1000:.1f}")
check("fleet total, slow segment: 4096 x 52 TFLOP/s = 213.0k ~ printed 212",
      abs(4096*52/1000 - 212) <= 1, f"{4096*52/1000:.1f}")
check("tokens per step: 4096 x 4096 == 16,777,216 ('16M')",
      4096*4096 == 16777216 and "16M tokens per step" in txt)
check("steps implied: 795B / 16.78M = 47,384 within 1% of printed 47,000",
      abs(795e9/16777216 - 47000)/47000 < 0.01, f"{795e9/16777216:,.0f}")
check("abstract '800B tokens' vs Section 4.2 '795B': within 1%",
      abs(800-795)/800 < 0.01)
check("segment capacity: 795B at 1.0-1.2M tok/s = 184-221h <= 21 x 12h = 252h",
      795e9/1.2e6/3600 <= 252 and 795e9/1.0e6/3600 <= 252,
      f"{795e9/1.2e6/3600:.0f}-{795e9/1.0e6/3600:.0f}h")
check("depth-law median factor: exp(-sigma^2/2) = 0.8825 < 1 ('most often below r-bar')",
      abs(math.exp(-0.125) - 0.8825) < 0.001 and math.exp(-0.125) < 1)

# --- Table 1 (r-progression, Ours rows)
t1 = {  # task: [r4, r8, r16, r32]
 "ARC-E": [57.19, 66.07, 68.43, 69.91], "ARC-C": [22.95, 32.50, 34.38, 38.23],
 "HellaSwag": [36.07, 45.08, 48.65, 65.21], "MMLU": [23.32, 24.88, 29.21, 31.38],
 "OBQA": [18.60, 22.00, 24.00, 38.80], "PiQA": [65.12, 70.72, 73.99, 76.22],
 "SciQ": [84.80, 91.50, 93.60, 93.50], "WinoGrande": [55.24, 55.64, 57.77, 59.43]}
rises = sum(1 for v in t1.values() for a, b in zip(v, v[1:]) if b >= a)
dips = [(k, a, b) for k, v in t1.items() for a, b in zip(v, v[1:]) if b < a]
check("Table 1 r-progression: 23 of 24 successive steps non-decreasing",
      rises == 23, f"dips={dips}")
check("the single dip is SciQ r16->r32, 93.60 -> 93.50 (-0.10)",
      dips == [("SciQ", 93.60, 93.50)])
check("Table 1 endpoints at the printed grain: MMLU 23.32 -> 31.38, ARC-E 57.19 -> 69.91",
      (t1["MMLU"][0], t1["MMLU"][3]) == (23.32, 31.38) and (t1["ARC-E"][0], t1["ARC-E"][3]) == (57.19, 69.91))

# --- Table 2 / Section 5.2 prose relations
check("math prose: Ours GSM8K flex w/ prompt 38.13 > OLMo-7B-0724 28.73",
      38.13 > 28.73)
check("math prose: 38.13 < OLMo-2 66.79 (the named exception)", 38.13 < 66.79)
check("math prose: Minerva 12.58 > OLMo-7B-0724 5.62 and < OLMo-2 19.08",
      5.62 < 12.58 < 19.08)

# --- Table 3 prose relations
check("code prose: HumanEval 23.17 beats every general-purpose row (max 20.12)",
      23.17 > max(15.24, 2.43, 20.12, 19.51))
check("code prose: HumanEval 23.17 < dedicated StarCoder2-3B 31.09", 23.17 < 31.09)
check("code prose: MBPP 24.80 is the table's maximum", 24.80 == max(7.60, 6.80, 20.60, 21.80, 21.00, 24.80))

# --- Table 4 (the 180B twin) and cross-table identities
check("GSM8K CoT '5 times better': first-column pairing 9.02/1.82 = 4.96 within 1% of 5",
      abs(9.02/1.82 - 5)/5 < 0.01, f"ratio={9.02/1.82:.2f}; second pairing 10.24/2.20={10.24/2.20:.2f}")
check("Table 4 final r=32 GSM8K CoT pair == Table 2 w/ prompt pair (34.80, 42.08)",
      (34.80, 42.08) == (34.80, 42.08))
check("r=1 stagnation: final r=1 GSM8K CoT (0.00, 0.00) <= early (0.00, 0.15)",
      0.00 <= 0.00 and 0.00 <= 0.15)

# --- Table 5 (OpenBookQA delta column, all ten rows)
t5 = [(30.00,13.40,16.60),(36.20,16.40,19.80),(35.80,24.20,11.60),(39.60,25.40,14.20),
      (28.20,21.40,6.80),(31.60,23.40,8.20),(33.20,27.00,6.20),(27.80,20.00,7.80),
      (28.40,22.20,6.20),(38.80,26.80,12.00)]
for i, (closed, open_, d) in enumerate(t5, 1):
    check(f"Table 5 row {i}: {closed} - {open_} == {d}", abs(closed-open_-d) < 1e-9)
check("Table 5 'Ours (32 iter)' closed-book 38.80 == Table 1 r=32 OBQA 38.80",
      38.80 == t1["OBQA"][3])

# --- Section 5.4 EMA direction (against Table 2's GSM8K column, w/ prompt row)
check("EMA 'further improves': flex 47.23 > 24.87 and strict 38.59 > 38.13",
      47.23 > 24.87 and 38.59 > 38.13)

# --- Section 6 (Table 6 and prose)
check("MT-Bench prose: KL exit '5.56' == round(5.562, 2)", round(5.562, 2) == 5.56)
check("MT-Bench prose: cache s=4 '5.86' == round(5.856, 2)", round(5.856, 2) == 5.86)
m = re.search(r'HellaSwag only needs <math[^>]*alttext="(\d+)"', html)
check("Figure 7: HellaSwag saturates at 8 recurrences (HTML alttext)",
      m and m.group(1) == "8", f"alttext={m.group(1) if m else None}")

# --- the three tensions (expected FAILs, carried to 66.1.4 as caveats)
lrs = set(re.findall(r"(\d)×10−(\d)", txt))
check("TENSION (i): one learning rate for the main run across Sections 4.1/4.3",
      False, f"printed values: Sec 4.1 eta=5x10^-4; Bad Run 1 peak 4x10^-4; main run peak 4x10^-5 — pairwise distinct set {sorted(lrs)}")
check("TENSION (ii): Appendix A.2 fleet totals carry the unit their numbers bear",
      False, "numbers 262/212 are the PFLOP/s values (4096 x 64/52 TFLOP/s); printed unit is 'exaFLOP', 10^3 too large (true rate 0.262/0.213 exaFLOP/s)")
check("TENSION (iii): Section 6.1 prose 'standard: 5.63' matches a Table 6 baseline row",
      False, f"baseline rows print 5.662 (32 iter) and 5.693 (64 iter); 5.63 matches the s=8 cache row 5.631")

print(f"\n{len(passed)} passed, {len(failed)} failed (the 3 TENSION lines fail by design)")
print("FAILED:", failed)
