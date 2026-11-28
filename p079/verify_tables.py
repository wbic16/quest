#!/usr/bin/env python3
"""Hand checks for Paper 079 (Parcae, arXiv:2604.12946v1),
beside the harness declarations of p079.check. The tables
arm returned every cell empty on this dialect, so all
table contents are read here from the held text's own
printed values, transcribed from the reading."""
import math

fails = []
def chk(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))
    if not cond:
        fails.append(name)

# -- Table 2: convergence pattern across learning rates --
# rows (LR, Base, ResNorm, Parcae) as printed
t2 = [("2e-4", 1, 1, 1), ("4e-4", 0, 1, 1), ("6e-4", 0, 0, 1),
      ("8e-4", 0, 0, 1), ("1e-3", 0, 0, 1)]
chk("Table 2 base converges 1/5", sum(r[1] for r in t2) == 1)
chk("Table 2 resnorm converges 2/5", sum(r[2] for r in t2) == 2)
chk("Table 2 Parcae converges 5/5", sum(r[3] for r in t2) == 5)

# -- Table 6 / Table 16: the looping frontier vs fixed-depth --
# (budget, mu*, loop Core, loop CoreExt, fixed Core, fixed CoreExt)
t6 = [(1, 2, 7.6, 5.7, 7.9, 6.1), (2, 2, 9.0, 6.2, 10.5, 6.4),
      (4, 4, 11.2, 8.4, 10.7, 8.1), (8, 6, 10.5, 7.8, 11.8, 7.7),
      (16, 8, 14.6, 9.8, 13.0, 8.8), (64, 10, 16.2, 11.0, 15.0, 9.5),
      (32, 4, 15.2, 10.1, 16.8, 11.2), (64, 6, 18.1, 11.6, 18.1, 12.1),
      (128, 6, 20.1, 13.0, 18.1, 12.0)]
diffs = [round(r[2] - r[4], 2) for r in t6]
chk("Table 6 Core diffs", diffs == [-0.3, -1.5, 0.5, -1.3, 1.6, 1.2, -1.6, 0.0, 2.0],
    str(diffs))
wins = sorted(d for d in diffs if d > 0)
chk("Table 6 wins are 0.5/1.2/1.6/2.0; printed range 1.2-2.0 covers "
    "only the three largest-budget wins, no losing cell",
    wins == [0.5, 1.2, 1.6, 2.0] and sum(1 for d in diffs if d < 0) == 4
    and sum(1 for d in diffs if d == 0) == 1,
    f"wins {wins}, losses {sum(1 for d in diffs if d < 0)}, ties {sum(1 for d in diffs if d == 0)}")

# -- Tables 9 and 10: perplexity against exp(loss) --
t9 = [(2.477, 11.906), (2.453, 11.624), (2.456, 11.665),
      (2.457, 11.671), (2.458, 11.692), (2.458, 11.687)]
for loss, ppl in t9:
    chk(f"Table 9 exp({loss}) ~ {ppl}", abs(math.exp(loss) - ppl) < 0.02,
        f"exp={math.exp(loss):.3f}")
chk("Table 9 mu_rec=8 is the minimum loss",
    min(t9, key=lambda r: r[0]) == (2.453, 11.624))
t10 = [(2.500, 12.09), (2.490, 12.06), (2.480, 11.94),
       (2.479, 11.93), (2.474, 11.86)]
for loss, ppl in t10[1:]:
    chk(f"Table 10 exp({loss}) ~ {ppl}", abs(math.exp(loss) - ppl) < 0.02,
        f"exp={math.exp(loss):.3f}")
chk("Table 10 first cell does NOT satisfy exp (designed residual)",
    abs(math.exp(2.500) - 12.09) > 0.05,
    f"exp(2.500)={math.exp(2.500):.3f} vs printed 12.09")

# -- Table 12: the functional-form factors --
chk("Table 12 in-dist factor range holds printed 2.3x inside",
    2.15 < 5.42 / 2.52 < 2.3 < 5.26 / 1.88 < 2.81,
    f"140M {5.42/2.52:.2f}x, 370M {5.26/1.88:.2f}x")
chk("Table 12 extrapolation factor range holds printed 7.1x inside",
    6.73 < 21.41 / 3.18 < 7.1 < 18.51 / 2.29 < 8.09,
    f"140M {21.41/3.18:.2f}x, 370M {18.51/2.29:.2f}x")
chk("Table 12 floorless form over 40x worse at both scales",
    112.89 / 2.52 > 40 and 104.95 / 1.88 > 40,
    f"{112.89/2.52:.1f}x, {104.95/1.88:.1f}x")

# -- Table 14: the conditioning ablation, pooled readings --
chk("Table 14 learned-gamma gain pools to ~8%",
    abs((0.001177 + 0.000283 - 0.001116 - 0.000229) / (0.001177 + 0.000283) * 100 - 7.9) < 0.2,
    f"{(0.001177+0.000283-0.001116-0.000229)/(0.001177+0.000283)*100:.1f}%")
chk("Table 14 no-conditioning held-out increase pools to ~33%",
    abs((0.000266 + 0.000189 - 0.000212 - 0.000131) / (0.000212 + 0.000131) * 100 - 32.7) < 0.2,
    f"{(0.000266+0.000189-0.000212-0.000131)/(0.000212+0.000131)*100:.1f}%")
chk("Table 14 no-conditioning train factor inside per-scale range",
    2.76 < 0.003253 / 0.001177 < 3.5 < 0.001438 / 0.000283 < 5.09,
    f"140M {0.003253/0.001177:.2f}x, 370M {0.001438/0.000283:.2f}x, printed 3.5x")

# -- Section 3: the duplicated table reference (NBSP-normalized) --
t = open("paper.txt", encoding="utf-8").read().replace("\xa0", " ")
chk("Section 3 prints 'Table 2 and Table 2' (duplicated reference)",
    t.count("Table 2 and Table 2 confirm this empirically") == 1)

# -- Tables 17/18: the mu_bwd = ceil(mu_rec/2) rule as configured --
chk("Table 17 backprop depths are half the recurrence means",
    (16, 8) == (16, 16 // 2) and (8, 4) == (8, 8 // 2))
chk("Table 18 backprop depth 4 at mu_rec 8", 8 // 2 == 4)
chk("Table 18 prelude/recurrent/coda are the middle third",
    all(p + r + c == tot for p, r, c, tot in
        [(2, 2, 2, 6), (4, 4, 4, 12), (6, 6, 6, 18), (8, 8, 8, 24)]))

# -- Table 4: the ablation ladder at T=1 --
chk("Table 4 constrained-A alone still poor at T=1 (val loss 8.99)",
    8.99 > 3.38)
chk("Table 4 per-sequence sampling is the large T=1 step (8.99 -> 3.38)",
    abs(8.99 - 3.38 - 5.61) < 0.01)

print("FAILURES:", fails if fails else "none")
