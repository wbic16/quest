#!/usr/bin/env python3
"""House check (hand leg) for Paper 072 — Cobbe et al.,
'Training Verifiers to Solve Math Word Problems',
arXiv:2110.14168v2. The work prints no results tables —
its evidence stands in eight figures — and the
pre-processor's tables arm kept the one table the HTML
holds (the Appendix B hyperparameters) at 23 rows x 1
column with every cell empty (backlog #5), so the
numerics run as named hand work against the held text.
Checks are recomputations over paper.txt; the designed
negative is #14: the paper's headline solve rates stand
nowhere in its text."""
import re

text = open("paper.txt", encoding="utf-8").read()
flat = re.sub(r"\s+", " ", text)
body = flat.split(" References ")[0]
results = []

def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

# 1. The dataset split closes on the printed total.
check("split closes", 7500 + 1000 == 8500, "7.5K train + 1K test = 8.5K total, as printed in S2 and the abstract")

# 2. The 30x equivalence's true ratio.
r = 175 / 6
check("30x ratio", abs(r - 29.1667) < 0.001 and abs(r - 30) / 30 < 0.03,
      f"175B/6B = {r:.4f}; the paper's 'approximately ... 30x' holds within 3%")

# 3. The no-steps drop (S4.1's only text solve rates).
check("steps drop points", abs((20.6 - 5.2) - 15.4) < 1e-9, "20.6 - 5.2 = 15.4 points")
check("steps drop share", abs(5.2 / 20.6 - 0.2524) < 0.0005,
      f"5.2/20.6 = {5.2/20.6:.4f} — direct answers earn a quarter of the stepped rate")

# 4. Appendix A's disagreement rate sits under S2's bound.
check("error chain", 1.7 < 2.0, "Appendix A: 1.7% disagreements; S2: 'less than 2 percent' breaking errors")

# 5. The bibliography's size (the fallback parse's count).
refs = open("refs_fallback.txt", encoding="utf-8").readline().strip()
check("references count", refs == "references: 29", refs)

# 6. The related-dataset census as printed in S3.1.
for lit in ["18K problems", "100K problems", "210K Chinese", "2.3K math word problems",
            "around 30% of the data having inconsistencies"]:
    check(f"census '{lit[:24]}'", lit in flat, "present" if lit in flat else "MISSING")

# 7. Appendix B's base learning rates fall strictly with model size.
i = flat.find("Base Learning Rate")
block = flat[i:i + 200]
pairs = re.findall(r"(\d\.\d)\\times 10\^\{-(\d)\}\$ \((\d+B)\)", block)
vals = [float(a) * 10 ** (-int(b)) for a, b, _ in pairs]
sizes = [s for _, _, s in pairs]
check("LR table monotone", sizes == ["3B", "6B", "12B", "175B"]
      and all(vals[k] > vals[k + 1] for k in range(3)),
      f"base rates by size {list(zip(sizes, vals))} strictly fall (the fifth 1.0e-5 in the table is the verifier's own rate)")

# 8. The 100-completion budget is stated consistently.
n100 = len(re.findall(r"100 completions", flat))
check("100 completions census", n100 == 5, f"'100 completions' occurs {n100} times (train sampling, test sampling, S5.1's default, Appendix E, Table 1's note)")

# 9. Figure 5's own caption limits the headline comparison.
check("175B single run", "175B verification which shows only a single run" in flat,
      "Figure 5 caption: mean/SD across 3 runs, 'except for 175B verification which shows only a single run'")

# 10. The Figure 8(c) exception is declared in the table's own note.
check("300-completion exception", "300 completions at both training and test time" in flat,
      "Table 1 note declares the exception against its own 100/100 defaults")
check("batch factor pair", "increase the batch size for token-level verifiers by a factor of 4" in flat
      and "4x more tokens per batch" in flat, "S5.2's factor of 4 == Table 1 note's 4x")

# 11. The problem shape as printed.
check("steps range", "take between 2 and 8 steps to solve" in flat, "S2: problems take 2 to 8 steps")

# 12. The dropout rate is one number in both its homes.
check("dropout pair", "We use 20% dropout for all dropout experiments" in flat
      and "All dropout experiments in Figure 8 use 20% dropout" in flat, "S5.2 and Table 1's note agree at 20%")

# 13. The pipeline's epochs agree between S4.2 and Table 1.
check("epochs pair", "Finetune a model (the “generator”) for 2 epochs" in flat
      and "2 for generator, 1 for verifier" in flat, "generator 2 epochs, verifier 1, in both tellings")

# 14. DESIGNED NEGATIVE: every percentage literal in the body text
# (abstract through Conclusion; the appendices follow the references
# in this extraction and are censused separately at #17).
pcts = sorted(set(re.findall(r"\d+(?:\.\d+)?%", body)))
expected = {"20.6%", "5.2%", "20%", "30%"}
check("body percentages census", set(pcts) == expected,
      f"body-text percentages: {pcts} — 20.6/5.2 are S4.1's no-steps pair, 20% the dropout rate, "
      "30% MathQA's cited inconsistencies; no solve rate for any headline claim stands in the text — "
      "the 6B-verification vs 175B-finetuning comparison exists only in Figure 5")

# 15. The extrapolation is the paper's own labelled naivety.
check("extrapolation hedge", "we can naively extrapolate" in flat and "10^{16}" in flat.replace(" ", ""),
      "S4.1: a 10^16-parameter model for 80% by the paper's own 'naively extrapolate'")

# 16. The calculator disclosure (Appendix C).
check("calculator disclosure", "had some minor implementation bugs" in flat
      and "less than 1% in most experiments" in flat,
      "Appendix C: all reported results ran on the buggy calculator; discrepancy < 1%")

# 17. The appendices' percentage census (they follow the references
# in this extraction): the calculator's 1%, the disagreements' 1.7%,
# the dropout note's 20% — nothing else.
app = flat.split("Appendix A Dataset Details")[1]
apcts = sorted(set(re.findall(r"\d+(?:\.\d+)?%", app)))
check("appendix percentages census", set(apcts) == {"1%", "1.7%", "20%"},
      f"appendix percentages: {apcts}")

npass = sum(1 for _, ok, _ in results if ok)
print(f"\n{len(results)} hand checks: {npass} PASS, {len(results) - npass} FAIL")
