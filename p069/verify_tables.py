#!/usr/bin/env python3
"""Paper 069 hand checks (named hand work): the numeric claims of
Chen, Zhang & Hinton, 'Analog Bits', arXiv:2208.04202v2, against
the paper's own tables and algorithms as printed in the held text
(paper.txt). The pre-processor's tables arm empties most numeric
cells on this dialect (backlog #5), so the values below are
transcribed from the held text's table layer, which is complete;
every value was read against paper.txt. Two checks are designed
negatives: the Figure 10 caption FIDs against Table 1, and Table
3's 10-step BLEU against Table 4's 10-step row maximum."""
import math
import random

results = []
def check(name, ok, detail=""):
    results.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

# ---- Table 1 — CIFAR-10 FIDs (unconditional, conditional)
T1 = {  # method: (uncond, cond or None)
    "DDPM continuous": (3.17, None),
    "DDPM repro": (3.14, 2.95),
    "D3PM Gauss+Logistic": (7.34, None),
    "tauLDR-10": (3.74, None),
    "BD uint8": (3.48, 2.72),
    "BD gray": (3.86, 2.94),
    "D3PM uniform": (51.27, None),
    "D3PM absorbing": (30.97, None),
    "AR Transformer": (12.75, None),
    "BD uint8(rand)": (6.93, 6.43),
}
check("T1 intro claim: best AR FID 12.75 vs BD uint8(rand) 6.93",
      T1["AR Transformer"][0] == 12.75 and T1["BD uint8(rand)"][0] == 6.93
      and T1["BD uint8(rand)"][0] < T1["AR Transformer"][0])
check("T1 BD uint8 beats every discrete-state entry (uncond)",
      T1["BD uint8"][0] < min(T1["D3PM Gauss+Logistic"][0], T1["tauLDR-10"][0],
                              T1["D3PM uniform"][0], T1["D3PM absorbing"][0]))
check("T1 BD uint8(rand) beats every entry of its own (categorical) section",
      T1["BD uint8(rand)"][0] < min(T1["D3PM uniform"][0], T1["D3PM absorbing"][0],
                                    T1["AR Transformer"][0]))
check("T1 BD uint8(rand) does NOT beat the ordinal section's tauLDR-10 3.74",
      T1["BD uint8(rand)"][0] > T1["tauLDR-10"][0])
check("T1 BD uint8 conditional 2.72 beats continuous DDPM repro 2.95",
      T1["BD uint8"][1] < T1["DDPM repro"][1])
check("T1 BD uint8 uncond 3.48 near continuous DDPM 3.17 (gap 0.31)",
      abs(T1["BD uint8"][0] - T1["DDPM continuous"][0] - 0.31) < 1e-9)

# ---- token counts in the abstract / introduction
check("CIFAR-10 tokens 32*32*3 = 3072 (the '3K' and the 3072 steps)",
      32 * 32 * 3 == 3072)
check("ImageNet-64 tokens 64*64*3 = 12288 (the '12K')",
      64 * 64 * 3 == 12288)
check("captioning bits: ceil(log2 32000) = 15; 64 tokens * 15 = 960",
      math.ceil(math.log2(32000)) == 15 and 64 * 15 == 960)
check("bits for K=256: ceil(log2 256) = 8", math.ceil(math.log2(256)) == 8)

# ---- Table 2 — ImageNet 64x64 class-conditional FIDs
T2 = {"DDPM continuous": 3.43, "BD uint8": 4.84, "BD gray": 5.14, "BD rand": 8.76}
check("T2 prose order: continuous best, uint8 < gray < rand worst",
      T2["DDPM continuous"] < T2["BD uint8"] < T2["BD gray"] < T2["BD rand"])

# ---- Table 3 — captioning (BLEU-4, CIDEr, ROUGE-L)
T3 = {"AR": (33.9, 1.18, 0.57), "BD5": (31.5, 1.00, 0.55),
      "BD10": (34.5, 1.13, 0.57), "BD20": (34.7, 1.15, 0.58),
      "BD40": (34.4, 1.15, 0.57)}
check("T3 BD20 beats AR on BLEU-4 (34.7 > 33.9) and ROUGE-L (0.58 > 0.57)",
      T3["BD20"][0] > T3["AR"][0] and T3["BD20"][2] > T3["AR"][2])
check("T3 BD never reaches AR on CIDEr (best 1.15 < 1.18)",
      max(v[1] for k, v in T3.items() if k != "AR") < T3["AR"][1])
check("T3 BD10 already beats AR on BLEU-4 (34.5 > 33.9)",
      T3["BD10"][0] > T3["AR"][0])

# ---- Table 4 — BLEU-4 by steps x time difference (td = 0..8)
T4 = {5:  [17.1, 27.8, 30.8, 31.5, 31.6, 31.5, 31.5, 31.5, 31.6],
      10: [17.6, 26.3, 30.7, 32.6, 33.4, 34.0, 34.3, 34.5, 34.6],
      20: [20.0, 27.9, 30.6, 32.0, 32.3, 33.9, 34.4, 34.7, 34.5],
      40: [20.7, 27.5, 30.7, 32.2, 32.9, 33.2, 33.8, 34.4, 34.4]}
check("T4 td=0 is the worst cell of every row",
      all(r[0] == min(r) for r in T4.values()))
check("T4 every row gains >= 13.7 BLEU from td=0 to its best",
      all(max(r) - r[0] >= 13.7 for r in T4.values()),
      "; ".join(f"{k}: +{max(v)-v[0]:.1f}" for k, v in T4.items()))
check("T4 40-step row max 34.4 == T3 40-step BLEU 34.4",
      max(T4[40]) == T3["BD40"][0])
check("T4 20-step row max 34.7 == T3 20-step BLEU 34.7",
      max(T4[20]) == T3["BD20"][0])
check("T4 5-step row max 31.6 == T3 5-step BLEU 31.5 (DESIGNED NEGATIVE)",
      max(T4[5]) == T3["BD5"][0], f"T4 max {max(T4[5])} vs T3 {T3['BD5'][0]}")
check("T4 10-step row max 34.6 == T3 10-step BLEU 34.5 (DESIGNED NEGATIVE)",
      max(T4[10]) == T3["BD10"][0], f"T4 max {max(T4[10])} vs T3 {T3['BD10'][0]}")

# ---- Table 6 — encodings x losses, unconditional CIFAR-10 FID
T6 = {"one-hot": (46.32, 26.82, 29.49), "uint8": (3.48, 3.53, None),
      "gray": (3.86, 3.71, None), "rand": (6.93, 49.29, None)}  # (l2, logistic, softmax)
check("T6 one-hot l2 46.32 is an order worse than uint8 l2 3.48",
      T6["one-hot"][0] > 10 * T6["uint8"][0])
check("T6 rand under logistic loss 49.29 vs l2 6.93 (7x worse)",
      T6["rand"][1] / T6["rand"][0] > 7)
check("T6 uint8/gray rows agree with Table 1 unconditional cells",
      T6["uint8"][0] == T1["BD uint8"][0] and T6["gray"][0] == T1["BD gray"][0]
      and T6["rand"][0] == T1["BD uint8(rand)"][0])

# ---- Table 7 — samplers on ImageNet-64 (rows: sampler@NFE; cols uint8, gray, rand)
T7 = {("DDIM", 1000): (5.51, 5.14, 58.45), ("DDPM", 1000): (7.71, 6.91, 64.08),
      ("DDIM", 400): (5.00, 5.52, 38.44), ("DDPM", 400): (4.84, 5.37, 40.91),
      ("DDIM", 100): (8.80, 11.31, 8.76), ("DDPM", 100): (13.04, 12.77, 9.25),
      ("DPM-Solver", 30): (7.85, 9.64, 10.39), ("DPM-Solver", 50): (6.46, 7.61, 10.96)}
rand_ddim = [T7[("DDIM", n)][2] for n in (100, 400, 1000)]
check("T7 rand under DDIM worsens strictly as NFE grows (8.76 < 38.44 < 58.45)",
      rand_ddim == sorted(rand_ddim) and len(set(rand_ddim)) == 3)
check("T7 headline uint8 4.84 == DDPM@400 uint8 cell (best-over-sweep)",
      T7[("DDPM", 400)][0] == T2["BD uint8"])
check("T7 headline gray 5.14 == DDIM@1000 gray cell",
      T7[("DDIM", 1000)][1] == T2["BD gray"])
check("T7 headline rand 8.76 == DDIM@100 rand cell (fewest steps wins)",
      T7[("DDIM", 100)][2] == T2["BD rand"])
check("T7 DPM-Solver@30 rand 10.39 far above DDIM@1000 rand on quality terms",
      T7[("DPM-Solver", 30)][2] < T7[("DDIM", 1000)][2])

# ---- Table 8 — self-conditioning with DPM-Solver (20 NFE, 30 NFE)
T8 = {"eps w/o": (6.10, 5.58), "eps w/": (4.24, 4.15),
      "x0 w/o": (12.13, 11.05), "x0 w/": (6.94, 6.43)}
check("T8 self-conditioning improves all four cells",
      T8["eps w/"][0] < T8["eps w/o"][0] and T8["eps w/"][1] < T8["eps w/o"][1]
      and T8["x0 w/"][0] < T8["x0 w/o"][0] and T8["x0 w/"][1] < T8["x0 w/o"][1])

# ---- Table 9 — best FIDs by self-conditioning strategy (uint8, gray, rand)
T9 = {"default": (4.84, 5.14, 8.76), "momentum": (4.85, 5.14, 8.51),
      "self-guidance": (5.15, 5.65, 7.87)}
check("T9 default row == Table 2 row entire",
      T9["default"] == (T2["BD uint8"], T2["BD gray"], T2["BD rand"]))
check("T9 self-guidance is the best rand strategy (7.87 < 8.51 < 8.76)",
      T9["self-guidance"][2] < T9["momentum"][2] < T9["default"][2])
check("T9 self-guidance is the worst uint8 strategy (5.15 > 4.85 > 4.84)",
      T9["self-guidance"][0] > T9["momentum"][0] > T9["default"][0])

# ---- Figure 10 / 11 caption FIDs against Tables 1 / 2
FIG10 = {"DDPM": 3.14, "BD uint8": 3.71, "BD gray": 3.88, "BD rand": 6.93}
check("Fig10 DDPM caption 3.14 == T1 reproduction cell", FIG10["DDPM"] == T1["DDPM repro"][0])
check("Fig10 rand caption 6.93 == T1 rand cell", FIG10["BD rand"] == T1["BD uint8(rand)"][0])
check("Fig10 uint8 caption 3.71 == T1 uint8 cell 3.48 (DESIGNED NEGATIVE)",
      FIG10["BD uint8"] == T1["BD uint8"][0], f"caption {FIG10['BD uint8']} vs table {T1['BD uint8'][0]}")
check("Fig10 gray caption 3.88 == T1 gray cell 3.86 (DESIGNED NEGATIVE)",
      FIG10["BD gray"] == T1["BD gray"][0], f"caption {FIG10['BD gray']} vs table {T1['BD gray'][0]}")
FIG11 = {"DDPM continuous": 3.43, "BD uint8": 4.84, "BD gray": 5.14, "BD rand": 8.76}
check("Fig11 captions == Table 2 entire",
      all(FIG11[k] == T2[k] for k in FIG11))

# ---- Appendix A: the cosine schedule and the DDIM step (Algorithms 3-4)
def gamma(t, ns=0.0002, ds=0.00025):
    return math.cos(((t + ns) / (1 + ds)) * math.pi / 2) ** 2
check("gamma(0) within 1e-6 of 1", abs(gamma(0) - 1) < 1e-6, f"{gamma(0):.9f}")
check("gamma(1) within 1e-4 of 0", abs(gamma(1)) < 1e-4, f"{gamma(1):.2e}")
check("gamma strictly decreasing on (0,1)",
      all(gamma(a / 50) > gamma((a + 1) / 50) for a in range(50)))
random.seed(69069)
worst = 0.0
for _ in range(2000):
    x0 = random.gauss(0, 1)
    eps = random.gauss(0, 1)
    t_now, t_next = 0.6, 0.35
    gn, gx = gamma(t_now), gamma(t_next)
    x_t = math.sqrt(gn) * x0 + math.sqrt(1 - gn) * eps
    eps_hat = (x_t - math.sqrt(gn) * x0) / math.sqrt(1 - gn)  # ddim_step's eps recovery
    x_next = math.sqrt(gx) * x0 + math.sqrt(1 - gx) * eps_hat  # ddim_step with x_pred = x0
    expect = math.sqrt(gx) * x0 + math.sqrt(1 - gx) * eps
    worst = max(worst, abs(x_next - expect))
check("DDIM step (Alg. 4) round-trips the forward noising exactly",
      worst < 1e-9, f"worst deviation {worst:.2e} over 2000 draws")

# ---- Algorithm 6's combination is the CFG form (Ho & Salimans 2021)
w = 3.0
a, b = 0.37, -1.29  # self-cond estimate, uncond estimate (scalars stand for vectors)
check("Alg.6 combination w*a + (1-w)*b == b + w*(a-b) (the 1.2.800 form)",
      abs((w * a + (1 - w) * b) - (b + w * (a - b))) < 1e-12)

npass = sum(1 for _, ok in results if ok)
print(f"\n{len(results)} checks: {npass} PASS, {len(results) - npass} FAIL")
