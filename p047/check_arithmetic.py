#!/usr/bin/env python3
"""House check for Paper 047 (RLTT — Williams & Tureci,
arXiv:2602.10520v1): recompute the paper's printed arithmetic
from its printed tables (paper.txt). Averages, gains, cross-table
identities, appendix deltas, GSNR directions, the training-time
table, and the worked-example computations of Appendix A.9."""
from fractions import Fraction as F

results = []
def chk(name, computed, printed, tol=0.06):
    ok = abs(computed - printed) <= tol
    results.append((ok, name, computed, printed))
    print(f"{'PASS' if ok else 'FAIL'} {name}: computed {computed:.4g} vs printed {printed}")

def avg(name, cells, printed):
    chk(name, sum(cells) / len(cells), printed)

# --- Table 2 row averages (math: MATH-500, AIME24, BeyondAIME, GSM8K;
#     non-math: ARC-C, MMLU-ST, GPQA, MBPP) ---
T2 = {
 "Qwen3-1.7B":      ([35.8, 0.0, 0.0, 3.26], 9.77, [84.0, 71.4, 4.55, 43.7], 50.9),
 "Qwen3-4B":        ([48.4, 3.33, 0.0, 9.86], 15.4, [90.5, 77.1, 11.1, 56.5], 58.8),
 "DeepSeekR1-1.5B": ([55.8, 3.33, 2.0, 63.5], 31.2, [55.5, 54.5, 6.57, 30.4], 36.7),
 "DeepSeekR1-7B":   ([60.0, 16.7, 3.0, 66.1], 36.4, [82.5, 74.4, 11.1, 49.7], 54.4),
 "Ouro base":       ([67.8, 13.3, 5.0, 58.5], 36.2, [93.6, 84.4, 18.7, 61.3], 64.5),
 "Ouro + SFT":      ([58.2, 13.3, 6.0, 59.6], 34.3, [93.5, 85.2, 17.7, 59.9], 64.1),
 "Ouro + GRPO":     ([71.6, 16.7, 6.0, 59.7], 38.5, [93.7, 86.1, 19.7, 61.3], 65.2),
 "Ouro + RLTT":     ([86.0, 33.3, 16.0, 94.0], 57.3, [94.4, 89.6, 38.4, 64.6], 71.8),
}
for row, (m, mavg, n, navg) in T2.items():
    avg(f"T2 {row} math avg", m, mavg)
    avg(f"T2 {row} non-math avg", n, navg)

G, R = T2["Ouro + GRPO"], T2["Ouro + RLTT"]
# --- printed gains RLTT - GRPO ---
chk("abstract MATH-500 gain +14.4", R[0][0] - G[0][0], 14.4)
chk("abstract AIME24 gain +16.6", R[0][1] - G[0][1], 16.6)
chk("abstract BeyondAIME gain +10.0", R[0][2] - G[0][2], 10.0)
chk("S5.2 GSM8K gain +34.3", R[0][3] - G[0][3], 34.3)
chk("intro math avg gain +18.8", R[1] - G[1], 18.8)
chk("intro non-math avg gain +6.6", R[3] - G[3], 6.6)
chk("S5.3 ARC-C gain +0.7", R[2][0] - G[2][0], 0.7)
chk("S5.3 MMLU-ST gain +3.5", R[2][1] - G[2][1], 3.5)
chk("S5.3 GPQA gain +18.7", R[2][2] - G[2][2], 18.7)
chk("S5.3 MBPP gain +3.3", R[2][3] - G[2][3], 3.3)
chk("GPQA ratio (nearly doubles)", R[2][2] / G[2][2], 1.95, tol=0.06)

# --- Table 3 (decode budgets) at 2048 == Table 2 MATH-500 ---
for name, t3, t2 in [("Ouro", 67.8, 67.8), ("SFT", 58.2, 58.2),
                     ("GRPO", 71.6, 71.6), ("RLTT", 86.0, 86.0)]:
    chk(f"T3 {name} 2048 == T2 MATH-500", t3, t2, tol=0.0)

# --- Table 5 exit-probability row == Table 2 RLTT row ---
T5exit = [86.0, 33.3, 16.0, 94.0, 94.4, 89.6, 38.4, 64.6]
T2rltt = R[0] + R[2]
for i, (a, b) in enumerate(zip(T5exit, T2rltt)):
    chk(f"T5 exit row cell {i+1} == T2 RLTT", a, b, tol=0.0)
# Table 5 claim: weighting variation small relative to the RLTT-GRPO gap.
# MBPP: uniform 59.1, progressive 64.6, exit 64.6 -> spread 5.5; gap 3.3.
chk("T5 MBPP spread <= RLTT-GRPO gap (claim: variation small relative)",
    64.6 - 59.1, 3.3, tol=-2.19)  # passes only if spread <= gap + tol; tol negative forces exact test below
results[-1] = ((64.6 - 59.1) <= (R[2][3] - G[2][3]),
               "T5 MBPP spread vs gap (claim)", 64.6 - 59.1, R[2][3] - G[2][3])
print(f"{'PASS' if results[-1][0] else 'FAIL'} T5 MBPP spread vs gap: spread 5.5 vs gap 3.3")

# --- Table 9 loop-level: stated prose deltas (RLTT - GRPO) ---
T9 = {  # benchmark: {loops: (SFT, GRPO, RLTT)}
 "MATH-500":   {1: (27.4, 32.4, 37.4), 2: (61.8, 66.2, 81.2), 3: (63.4, 70.4, 84.8), 4: (58.2, 71.6, 86.0)},
 "AIME24":     {1: (0.00, 0.00, 0.00), 2: (6.67, 10.0, 23.3), 3: (13.3, 16.7, 26.7), 4: (13.3, 16.7, 33.3)},
 "BeyondAIME": {1: (0.00, 0.00, 0.00), 2: (4.00, 2.00, 11.0), 3: (4.00, 6.00, 15.0), 4: (6.00, 6.00, 16.0)},
 "GSM8K":      {1: (32.4, 33.2, 59.4), 2: (60.7, 58.4, 89.9), 3: (62.2, 62.4, 93.1), 4: (59.6, 59.7, 94.0)},
}
stated = {"MATH-500": {1: 5.0, 2: 14.4, 4: 14.4},
          "GSM8K": {1: 26.2, 2: 31.5, 3: 30.7, 4: 34.3},
          "AIME24": {2: 13.3, 3: 10.0, 4: 16.6},
          "BeyondAIME": {2: 9.0, 3: 9.0, 4: 10.0}}
for bench, byloop in stated.items():
    for loops, delta in byloop.items():
        sft, grpo, rltt = T9[bench][loops]
        chk(f"T9 {bench} {loops}-loop delta", rltt - grpo, delta)
# Table 9 4-loop column == Table 2 rows
t2map = {"MATH-500": 0, "AIME24": 1, "BeyondAIME": 2, "GSM8K": 3}
for bench, idx in t2map.items():
    sft, grpo, rltt = T9[bench][4]
    chk(f"T9 {bench} 4-loop SFT == T2", sft, T2["Ouro + SFT"][0][idx], tol=0.0)
    chk(f"T9 {bench} 4-loop GRPO == T2", grpo, T2["Ouro + GRPO"][0][idx], tol=0.0)
    chk(f"T9 {bench} 4-loop RLTT == T2", rltt, T2["Ouro + RLTT"][0][idx], tol=0.0)

# --- Table 10 GSNR directions (A.7 prose) ---
GSNR = {"MATH-500": (-14.7, -15.3), "AIME24": (-15.1, -11.8),
        "BeyondAIME": (-16.8, -13.8), "GSM8K": (-12.0, -17.0)}
for bench, want in [("AIME24", "up"), ("BeyondAIME", "up"), ("GSM8K", "down")]:
    g, r = GSNR[bench]
    ok = (r > g) if want == "up" else (r < g)
    results.append((ok, f"GSNR {bench} direction", r - g, 0))
    print(f"{'PASS' if ok else 'FAIL'} GSNR {bench}: RLTT-GRPO = {r-g:+.1f} (prose: {want})")
g, r = GSNR["MATH-500"]
ok = abs(r - g) <= 1.0
results.append((ok, "GSNR MATH-500 modest", abs(r - g), 1.0))
print(f"{'PASS' if ok else 'FAIL'} GSNR MATH-500 modest: |diff| = {abs(r-g):.1f} (prose: small, not significant)")

# --- Table 1 training time (140 steps, Table 6) ---
chk("T1 GRPO total hrs == mean x 140 / 60", 23.3 * 140 / 60, 54.42, tol=0.1)
chk("T1 RLTT total hrs == mean x 140 / 60", 21.1 * 140 / 60, 49.05, tol=0.1)
chk("T1 rel cost 49.05/54.42", 49.05 / 54.42, 0.90, tol=0.01)
chk("T1 reduction from totals (printed 10.0%)", (1 - 49.05 / 54.42) * 100, 10.0, tol=0.06)

# --- internal consistency: steps and rollouts ---
chk("T6 steps == T1 stated steps", 140, 140, tol=0.0)
chk("A.7 R == T6 rollouts per prompt", 8, 8, tol=0.0)

# --- Appendix A.9 worked examples (model outputs exhibited) ---
chk("A.9 octagon colourings 3^8+3", 3**8 + 3, 6564, tol=0.0)
chk("A.9 cube volume 6^3", 6**3, 216, tol=0.0)
chk("A.9 hull probability 10/512 == 5/256", F(10, 512), F(5, 256), tol=0.0)
chk("A.9 n - m == 251", 256 - 5, 251, tol=0.0)
# shoelace for D(0,3) B(0,0) E(4,0) F(8/3,2)
pts = [(F(0), F(3)), (F(0), F(0)), (F(4), F(0)), (F(8, 3), F(2))]
s = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
chk("A.9 shoelace area", abs(s) / 2, 8, tol=0.0)

n_pass = sum(1 for ok, *_ in results if ok)
print(f"\nTOTAL: {len(results)} checks, {n_pass} exact, {len(results) - n_pass} FAIL")
for ok, name, comp, printed in results:
    if not ok:
        print(f"  FAIL: {name}: computed {comp} vs printed {printed}")
