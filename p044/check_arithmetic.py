#!/usr/bin/env python3
"""Paper 044 house check: recompute the printed arithmetic of
Du, Dong & Ning, arXiv:2509.26314v1 (Latent Thinking Optimization).
Values transcribed from the fetched HTML text (paper.txt)."""
fails = []
def chk(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not cond:
        fails.append(name)

cols = ["GSM8K", "GSM-Symbolic", "SVAMP", "CommonsenseQA", "MBPP"]
# Table 1 (Huginn-3.5B)
t1 = {
 "Base":            [0.326, 0.265, 0.517, 0.500, 0.278],
 "MV":              [0.333, 0.269, 0.511, 0.504, 0.288],
 "SelfCorr-Conf":   [0.342, 0.281, 0.524, 0.507, 0.288],
 "SelfCorr-Verbal": [0.262, 0.193, 0.518, 0.505, 0.226],
 "LTC-CoE-R":       [0.330, 0.259, 0.510, 0.504, 0.276],
 "LTC-CoE-C":       [0.324, 0.256, 0.516, 0.507, 0.280],
 "WMV-LRM":         [0.375, 0.301, 0.537, 0.509, 0.295],
 "LTO-LRM":         [0.385, 0.305, 0.538, 0.517, 0.299],
}
for j, c in enumerate(cols):
    col = {k: v[j] for k, v in t1.items()}
    best = max(col, key=col.get)
    chk(f"T1 best is LTO on {c}", best == "LTO-LRM", f"best={best} {col[best]}")
    rest = {k: v for k, v in col.items() if k != "LTO-LRM"}
    chk(f"T1 best baseline on {c} is WMV-LRM", max(rest, key=rest.get) == "WMV-LRM")
    d = t1["LTO-LRM"][j] - t1["Base"][j]
    print(f"     LTO-Base {c}: +{d:.3f} ({100*d/t1['Base'][j]:.1f}% rel)")

# Table 2 (general LLMs): LTO best in all 20 cells; 'up to 103%' claim
t2 = {
 "OLMo-7B":    {"Base": [0.124,0.078,0.297,0.464,0.244], "MV": [0.209,0.149,0.469,0.521,0.240], "LTO": [0.252,0.154,0.552,0.602,0.308]},
 "Llama-2-7B": {"Base": [0.223,0.204,0.473,0.399,0.189], "MV": [0.275,0.302,0.598,0.493,0.193], "LTO": [0.389,0.316,0.776,0.606,0.237]},
 "Llama-2-13B":{"Base": [0.306,0.273,0.521,0.398,0.247], "MV": [0.417,0.379,0.612,0.501,0.263], "LTO": [0.534,0.442,0.791,0.650,0.322]},
 "Mistral-7B": {"Base": [0.368,0.278,0.548,0.671,0.315], "MV": [0.529,0.413,0.624,0.687,0.334], "LTO": [0.565,0.462,0.771,0.708,0.388]},
}
maxrel = 0.0; argmax = None
for m, rows in t2.items():
    for j, c in enumerate(cols):
        chk(f"T2 LTO best {m}/{c}", rows["LTO"][j] == max(rows[k][j] for k in rows))
        rel = (rows["LTO"][j] - rows["Base"][j]) / rows["Base"][j]
        if rel > maxrel: maxrel, argmax = rel, f"{m}/{c}"
print(f"     max relative gain over base: {100*maxrel:.1f}% at {argmax}")
chk("S6.2 'up to 103%' claim", abs(maxrel - 1.03) < 0.01, f"max={100*maxrel:.2f}%")

# Table A3 32-step block vs Table 1 (same T=32 default): Base and MV rows identical;
# LTO row differs -- explained in text by mixed-step LRM training for Table A3.
a3_32 = {"Base": [0.326,0.265,0.517,0.500,0.278], "MV": [0.333,0.269,0.511,0.504,0.288], "LTO": [0.378,0.303,0.539,0.520,0.295]}
chk("A3 32-step Base == T1 Base", a3_32["Base"] == t1["Base"])
chk("A3 32-step MV == T1 MV", a3_32["MV"] == t1["MV"])
print("     A3 32-step LTO vs T1 LTO:", [round(a-b,3) for a,b in zip(a3_32["LTO"], t1["LTO-LRM"])],
      "(differs; A3 protocol trains the LRM on mixed-step trajectories)")

# G.4 diversity upper bounds (SVAMP, 1000 problems)
chk("G.4 16-step split sums to 1000", 427+437+136 == 1000)
chk("G.4 16-step bound (437+136)/1000=0.573", abs((437+136)/1000 - 0.573) < 1e-9)
chk("G.4 24-step split sums to 1000", 446+468+86 == 1000)
chk("G.4 24-step bound from split (468+86)/1000=0.554", abs((468+86)/1000 - 0.554) < 1e-9)
chk("G.4 24-step printed formula (468+85)/1000=0.554", abs((468+85)/1000 - 0.554) < 1e-9,
    f"printed formula gives {(468+85)/1000}")  # expected FAIL: one-unit typo in the formula
chk("G.4 32-step split sums to 1000", 454+486+60 == 1000)
chk("G.4 32-step bound (486+60)/1000=0.546", abs((486+60)/1000 - 0.546) < 1e-9)

# F.1 vs F.2: MBPP training-problem count
chk("MBPP train count consistent (F.1 374 vs F.2 373)", 374 == 373,
    "F.1 says 374 training problems; F.2 says 'only 373 training problems'")  # expected FAIL

# A5 'orders of magnitude' claim: reward compute vs base inference
for c, inf, rew in zip(cols, [39.5,43.0,6.0,7.3,20.4], [0.076,0.076,0.075,0.075,0.076]):
    print(f"     A5 ratio {c}: {inf/rew:.0f}x")
    chk(f"A5 ratio >= 50x on {c}", inf/rew >= 50)

print()
print("FAILS:", len(fails), fails)
