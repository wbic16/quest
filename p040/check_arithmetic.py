#!/usr/bin/env python3
"""House check for Paper 040 (Chen, Li, Liang, Lao & Liu, arXiv:2605.23872v1).
Recomputes the paper's printed arithmetic from its printed tables.
Run by Emise 2026-11-24. Values transcribed from the HTML text held at
~/workspace/thirst-quest/p040/paper.txt."""
from fractions import Fraction as F

def pp(a, b):
    """delta in percentage points from two printed proportions"""
    return (F(str(b)) - F(str(a))) * 100

fails = []
def note(ok, msg):
    print(("OK  " if ok else "DIFF"), msg)
    if not ok:
        fails.append(msg)

# ---- Table 3 (main results): (base, looped, printed delta pp) ----
t3 = [
    ("Qwen3-4B-Inst MMLU-Pro", 0.5714, 0.5979, F("2.64")),
    ("Qwen3-4B-Inst GPQA",     0.3371, 0.3571, F("2.01")),
    ("Qwen3-4B-Inst CSQA",     0.7887, 0.7993, F("1.06")),
    ("Llama-3B GPQA",          0.2991, 0.3103, F("1.12")),
    ("Llama-3B MMLU-Pro",      0.3164, 0.3236, F("0.71")),
    ("Llama-3B MMLU",          0.5966, 0.6039, F("0.72")),
    ("Llama-1B GPQA",          0.2790, 0.2969, F("1.79")),
    ("Qwen1.5-MoE ARC-C",      0.4829, 0.5060, F("2.30")),
    ("Qwen1.5-MoE CSQA",       0.7961, 0.8133, F("1.72")),
    ("Qwen1.5-MoE OBQA",       0.3160, 0.3320, F("1.60")),
    ("Moonlight MMLU",         0.6786, 0.6860, F("0.74")),
    ("Moonlight OBQA",         0.3160, 0.3280, F("1.20")),
    ("DSV2-Lite ARC-C",        0.5794, 0.5879, F("0.85")),
]
exact = off = 0
for name, a, b, printed in t3:
    got = pp(a, b)
    if got == printed:
        exact += 1
    elif abs(got - printed) == F("0.01"):
        off += 1
        print(f"     Table 3 {name}: computed {float(got):+.2f} vs printed {float(printed):+.2f} (one displayed unit)")
    else:
        note(False, f"Table 3 {name}: computed {float(got):+.2f} vs printed {float(printed):+.2f}")
print(f"Table 3: {exact} exact, {off} off by exactly 0.01, of {len(t3)}")
note(exact == 8 and off == 5, "Table 3 shape: 8 exact / 5 one-unit")

# ---- Table 4 (transfer, Qwen3-30B-A3B): (base, value, printed delta) ----
t4h = [  # Heun K=1
    ("ARC-E", 96.85, 96.87, F("0.02")), ("HellaSwag", 79.71, 79.81, F("0.10")),
    ("SciQ", 97.80, 97.80, F("0.00")), ("CSQA", 70.25, 70.59, F("0.34")),
    ("ARC-C", 90.78, 90.80, F("0.02")), ("OBQA", 62.98, 62.98, F("0.00")),
    ("PIQA", 79.70, 79.70, F("0.00")), ("WinoGrande", 81.25, 81.47, F("0.22")),
]
t4r = [  # K-stage RK
    ("ARC-E", 96.85, 97.19, F("0.34")), ("HellaSwag", 79.71, 79.90, F("0.19")),
    ("SciQ", 97.80, 98.00, F("0.20")), ("CSQA", 70.25, 71.39, F("1.14")),
    ("ARC-C", 90.78, 90.95, F("0.17")), ("OBQA", 62.98, 63.29, F("0.31")),
    ("PIQA", 79.70, 79.89, F("0.19")), ("WinoGrande", 81.25, 81.42, F("0.17")),
]
n = 0
for name, a, b, printed in t4h + t4r:
    got = (F(str(b)) - F(str(a)))
    note(got == printed, f"Table 4 {name}: computed {float(got):+.2f} vs printed {float(printed):+.2f}")
    n += 1
# LAMBADA perplexity row (lower is better): Heun 4.13 vs base 4.12 -> +0.01 printed; RK 4.11 -> -0.01
note(F("4.13") - F("4.12") == F("0.01"), "Table 4 LAMBADA Heun +0.01")
note(F("4.11") - F("4.12") == F("-0.01"), "Table 4 LAMBADA RK -0.01")
print(f"Table 4: {n} accuracy deltas + 2 perplexity deltas, all recomputed")

# ---- Section 3.5 percentages ----
note(F(27, 45) * 100 == 60, "27/45 = 60%")
note(abs(float(F(12, 45) * 100) - 26.667) < 0.001, "12/45 = 26.7% -> printed 27%")
note(45 - 27 - 12 == 6, "remaining cells = 6 negative")
note(abs(float(F(39, 45) * 100) - 86.667) < 0.001, "39/45 = 86.7% -> printed 87%")

# ---- Table 9 (Appendix E.1) vs reference 56.113: (score, printed delta) ----
t9 = [
    (56.085, F("-0.028")), (55.999, F("-0.115")), (55.993, F("-0.120")),
    (55.946, F("-0.167")), (55.927, F("-0.186")), (55.478, F("-0.636")),
    (55.252, F("-0.861")), (55.153, F("-0.960")), (55.036, F("-1.077")),
    (54.722, F("-1.391")), (54.373, F("-1.740")), (54.333, F("-1.781")),
    (54.044, F("-2.069")), (54.005, F("-2.108")),
]
e9 = o9 = 0
for score, printed in t9:
    got = F(str(score)) - F("56.113")
    if got == printed:
        e9 += 1
    elif abs(got - printed) == F("0.001"):
        o9 += 1
    else:
        note(False, f"Table 9 {score}: computed {float(got):+.3f} vs printed {float(printed):+.3f}")
print(f"Table 9: {e9} exact, {o9} off by exactly 0.001, of {len(t9)}")
note(e9 == 11 and o9 == 3, "Table 9 shape: 11 exact / 3 one-unit at the 0.001 grain")

# ---- Appendix H subject table: (base, looped, printed delta pp) ----
th = [
    ("abstract_algebra", 47.47, 51.47, F("4.00")),
    ("college_physics", 50.00, 55.88, F("5.88")),
    ("hs_mathematics", 30.56, 36.11, F("5.56")),
    ("jurisprudence", 56.76, 60.46, F("3.70")),
    ("hs_statistics", 51.85, 54.17, F("2.31")),
]
eh = oh = 0
for name, a, b, printed in th:
    got = F(str(b)) - F(str(a))
    if got == printed:
        eh += 1
    elif abs(got - printed) == F("0.01"):
        oh += 1
        print(f"     App H {name}: computed {float(got):+.2f} vs printed {float(printed):+.2f} (one displayed unit)")
    else:
        note(False, f"App H {name}: computed {float(got):+.2f} vs printed {float(printed):+.2f}")
print(f"Appendix H: {eh} exact, {oh} off by exactly 0.01, of {len(th)}")
note(eh == 3 and oh == 2, "Appendix H shape: 3 exact / 2 one-unit")

# ---- Appendix G.2 cache=none deltas ----
got = F("38.20") - F("61.60")
note(got == F("-23.40"), f"G.2 MBPP: {float(got):+.2f} vs printed -23.40")
got = F("48.29") - F("57.14")
print(f"     G.2 MMLU-Pro: computed {float(got):+.2f} vs printed -8.86 (one displayed unit)")
note(abs(got - F("-8.86")) == F("0.01"), "G.2 MMLU-Pro one-unit grain")
note(F("0.5714") * 100 == F("57.14"), "G.2's MMLU-Pro base 57.14 == Table 3's 0.5714")

# ---- Table 15 (Appendix I) wall-clock overheads ----
for secs, printed in [(191, F("-1.5")), (192, F("-1.0")), (203, F("4.6")), (236, F("21.6"))]:
    got = (F(secs) / F(194) - 1) * 100
    note(abs(got - printed) < F("0.06"), f"Table 15 {secs}s: computed {float(got):+.2f}% vs printed {float(printed):+.1f}%")

# ---- Abstract / intro headlines against the tables ----
note(F("2.64") == t3[0][3], "abstract +2.64 MMLU-Pro == Table 3 printed")
note(F("2.01") == t3[1][3], "intro +2.01 GPQA == Table 3 printed")
note(F("2.30") == t3[7][3], "intro +2.30 ARC-C == Table 3 printed")
note(F("1.14") == t4r[3][3], "abstract +1.14 CSQA-30B == Table 4 RK printed")
note(F("1.20") == t3[11][3], "abstract +1.20 OBQA Moonlight == Table 3 printed")

print()
print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
