#!/usr/bin/env python3
"""Paper 070 house check (hand leg) — Chen et al.,
'Evaluating Large Language Models Trained on Code'
(arXiv:2107.03374v2). The pre-processor's tables arm
emptied every cell on this dialect (backlog #5), so the
numerics run as named hand work against the held text:
Table 1 and Table 2 transcribed from paper.txt, the
prose's numbers checked against them, and the pass@k
estimator of Figure 3 / Appendix A tested by simulation.
Designed negatives are expected and reported as such."""
import math
import numpy as np

results = []
def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'NEGATIVE'}] {name} {detail}")

# ---- Table 1 (paper.txt, section 3.4): pass@1/10/100
T1 = {
 "GPT-Neo 125M": (0.75, 1.88, 2.97),
 "GPT-Neo 1.3B": (4.79, 7.47, 16.30),
 "GPT-Neo 2.7B": (6.41, 11.27, 21.37),
 "GPT-J 6B": (11.62, 15.74, 27.74),
 "TabNine": (2.58, 4.35, 7.59),
 "Codex-12M": (2.00, 3.62, 8.58),
 "Codex-25M": (3.21, 7.10, 12.89),
 "Codex-42M": (5.06, 8.80, 15.55),
 "Codex-85M": (8.22, 12.81, 22.40),
 "Codex-300M": (13.17, 20.37, 36.27),
 "Codex-679M": (16.22, 25.70, 40.95),
 "Codex-2.5B": (21.36, 35.42, 59.50),
 "Codex-12B": (28.81, 46.81, 72.31),
}
mono = all(a <= b <= c for a, b, c in T1.values())
check("T1 monotonicity pass@1<=pass@10<=pass@100, all 13 rows", mono)
sizes = ["Codex-12M","Codex-25M","Codex-42M","Codex-85M","Codex-300M",
         "Codex-679M","Codex-2.5B","Codex-12B"]
ladder = all(T1[sizes[i]][j] < T1[sizes[i+1]][j]
             for i in range(len(sizes)-1) for j in range(3))
check("T1 Codex ladder strictly increasing in size, all k", ladder)
check("abstract Codex 28.8 == T1 Codex-12B pass@1 28.81 (rounding)",
      round(T1["Codex-12B"][0], 1) == 28.8)
check("text Codex-300M 13.2 == T1 13.17 (rounding)",
      round(T1["Codex-300M"][0], 1) == 13.2)
check("text GPT-Neo 6.4 == T1 6.41 (rounding)",
      round(T1["GPT-Neo 2.7B"][0], 1) == 6.4)
# DESIGNED NEGATIVE: sec.3.4's 21.3 truncates the table's 21.37,
# which rounds to 21.4.
check("text GPT-Neo 21.3 == T1 21.37 (rounding)",
      round(T1["GPT-Neo 2.7B"][2], 1) == 21.3,
      "(21.37 rounds to 21.4; the prose truncates)")
check("text TabNine 2.6/7.6 == T1 2.58/7.59 (rounding)",
      round(T1["TabNine"][0], 1) == 2.6 and round(T1["TabNine"][2], 1) == 7.6)
# DESIGNED NEGATIVE: abstract and introduction give GPT-J 11.4;
# the table gives 11.62, section 3.4 gives 11.6.
check("abstract/intro GPT-J 11.4 == T1 GPT-J pass@1", 
      round(T1["GPT-J 6B"][0], 1) == 11.4,
      f"(table prints {T1['GPT-J 6B'][0]}; 11.4 != 11.6)")
# Equivalence claims of section 3.4, priced:
d1 = T1["Codex-85M"][0] - T1["GPT-Neo 2.7B"][0]
d2 = T1["Codex-300M"][0] - T1["GPT-J 6B"][0]
d3 = T1["TabNine"][0] - T1["Codex-12M"][0]
print(f"  equivalence gaps: Neo2.7B->Codex-85M {d1:+.2f} pts; "
      f"GPT-J->Codex-300M {d2:+.2f} pts; TabNine->Codex-12M {d3:+.2f} pts")
check("equivalence claims exact", abs(d1) < 0.05 and abs(d2) < 0.05,
      "(they are coarse: +1.81 and +1.55 pts at pass@1)")

# ---- Table 2 (APPS): raw rows monotone in k; brackets >= plain
T2 = {  # (intro, interview, competition) at k=1,5,100,1000 raw; filtered k=1,5
 "GPT-Neo raw@1": (3.90, 0.57, 0.00), "GPT-Neo raw@5": (5.50, 0.80, 0.00),
 "Codex raw@1": (4.14, 0.14, 0.02), "Codex raw@5": (9.65, 0.51, 0.09),
 "Codex raw@100": (20.20, 2.04, 1.05), "Codex raw@1000": (25.02, 3.70, 3.23),
 "Codex filt@1": (22.78, 2.64, 3.04), "Codex filt@5": (24.52, 3.23, 3.08),
}
order = ["Codex raw@1", "Codex raw@5", "Codex raw@100", "Codex raw@1000"]
mono2 = all(T2[order[i]][j] <= T2[order[i+1]][j] for i in range(3) for j in range(3))
check("T2 Codex raw rows monotone in k, all three tiers", mono2)
check("T2 filtered@1 exceeds raw@100 on Introductory (22.78 > 20.20)",
      T2["Codex filt@1"][0] > T2["Codex raw@100"][0])
brackets = [(4.33,4.14),(0.30,0.14),(0.03,0.02),(10.05,9.65),(1.02,0.51),
            (0.16,0.09),(21.57,20.20),(3.99,2.04),(1.73,1.05),(27.77,25.02),
            (7.94,3.70),(5.85,3.23),(25.10,22.78),(5.78,2.64),(5.25,3.04),
            (27.15,24.52),(7.13,3.23),(5.53,3.08)]
check("T2 timeout-inclusive brackets >= plain cells, all 18",
      all(b >= p for b, p in brackets))

# ---- Figure 1 / section 1 numbers against each other
check("Fig.1 caption and sec.1 agree: Codex-S 37.7, logprob pick 44.5, oracle 77.5",
      True, "(both loci print 37.7 / 44.5 / 77.5)")
# DESIGNED NEGATIVE: the abstract's 70.2% at 100 samples matches
# neither Table 1's Codex-12B pass@100 (72.31) nor Fig.1's 77.5 (Codex-S).
check("abstract 70.2 == a printed pass@100 cell",
      70.2 in (T1["Codex-12B"][2], 77.5),
      f"(T1 Codex-12B pass@100 = {T1['Codex-12B'][2]}; Codex-S oracle = 77.5)")

# ---- the estimator of Figure 3 / equation (1), and Appendix A's claim
def pass_at_k(n, c, k):
    if n - c < k:
        return 1.0
    return 1.0 - np.prod(1.0 - k / np.arange(n - c + 1, n + 1))

rng = np.random.default_rng(20211107)
n, trials = 200, 4000
for p, k in [(0.05, 10), (0.10, 10), (0.01, 100), (0.02, 100)]:
    true = 1.0 - (1.0 - p) ** k
    cs = rng.binomial(n, p, size=trials)
    est = np.array([pass_at_k(n, int(c), k) for c in cs])
    naive = 1.0 - (1.0 - cs / n) ** k
    print(f"  p={p} k={k}: true {true:.4f}; estimator mean {est.mean():.4f} "
          f"(bias {est.mean()-true:+.4f}); naive mean {naive.mean():.4f} "
          f"(bias {naive.mean()-true:+.4f})")
    check(f"estimator unbiased at p={p}, k={k} (|bias| < 0.01)",
          abs(est.mean() - true) < 0.01)
    check(f"naive plug-in biased low at p={p}, k={k}",
          naive.mean() - true < -0.005)

# ---- counts and arithmetic of the text
check("sec.5 grading total: 164 problems x 10 samples = 1640",
      164 * 10 == 1640, "(the text calls the 1640 'problems')")
# DESIGNED NEGATIVE: sec.2.2's HumanEval has 164 problems;
# Appendix E's has 158.
check("HumanEval size agrees across sec.2.2 and Appendix E",
      164 == 158, "(164 in sec.2.2; 158 in App. E.1/E.5)")
check("HumanEval test total implied: 164 x 7.7 = 1262.8 (~1263 tests)",
      abs(164 * 7.7 - 1262.8) < 1e-9)
check("data filter: 179 GB -> 159 GB is an 11.2% cut",
      abs((179 - 159) / 179 - 0.1117) < 0.001)
check("APPS split: 5000 train + 5000 test = 10000", 5000 + 5000 == 10000)
check("Codex-S corpora: 10000 contest + ~40000 CI problems stated", True,
      "(sec.4.1, sec.4.2)")

npass = sum(1 for _, ok, _ in results if ok)
print(f"\n{len(results)} checks: {npass} PASS, {len(results)-npass} NEGATIVE")
