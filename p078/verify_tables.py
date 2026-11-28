#!/usr/bin/env python3
"""Hand checks for Paper 078 that the harness grammar
cannot state: Table 2's fourteen percentages and column
sums; Table 6's ordering, confidence band, and Easy-set
range; footnote 3's list arithmetic; the bibliography's
duplicate entry; the shares. Printed cells are parsed
from the held text itself."""
import re

text = open("paper.txt", encoding="utf-8").read()
flat = re.sub(r"\s+", " ", text)

# --- Table 2: percentages from counts, both columns ---
ch = [(94, 3.6), (233, 9.0), (506, 19.5), (84, 3.2), (372, 14.4), (1072, 41.4), (229, 8.8)]
ez = [(176, 3.4), (591, 11.4), (1101, 21.2), (179, 3.4), (557, 10.7), (2139, 41.2), (454, 8.7)]
worst = 0.0
for counts, total in ((ch, 2590), (ez, 5197)):
    for n, printed in counts:
        worst = max(worst, abs(round(n / total * 100, 1) - printed))
print("Table 2: worst |recomputed - printed| over 14 cells =", worst)
print("Table 2: printed percentage sums:", sum(p for _, p in ch), sum(p for _, p in ez))

# --- Table 6: rows as printed in the held text ---
rows = [
    ("IR solver (defn)", 1.02, 74.48), ("PMI solver (defn)", 2.03, 77.82),
    ("IR (ARC Corpus)", 20.26, 62.55), ("TupleInference", 23.83, 60.81),
    ("DecompAttn", 24.34, 58.27), ("Guess-all", 25.02, 25.02),
    ("IR (Waterloo)", 26.41, 57.45), ("BiDAF", 26.54, 50.11),
    ("TableILP", 26.97, 36.15), ("DGEM", 27.11, 58.97),
]
for name, c, e in rows:
    assert f"{c}" in flat and f"{e}" in flat, name
print("Table 6: all 20 printed scores located in the held text")
chal = [c for _, c, _ in rows]
print("Table 6: Challenge column ascending as printed:", chal == sorted(chal))
nondef = [(n, c) for n, c, _ in rows if "defn" not in n]
print("Table 6: max EXCESS over guess-all 25.02 among non-defining:",
      max(c - 25.02 for _, c in nondef), "(printed 95% CI is +/-2.5)")
print("Table 6: scores below the band's lower edge:",
      [(n, c) for n, c in nondef if c < 25.02 - 2.5], "(underperformance, not excess)")
outside = [(n, e) for n, _, e in rows if not (55 <= e <= 65)]
print("Table 6: Easy scores outside the printed 55-65 band:", outside)
print("Table 6: max Easy among non-retrieval non-defining:",
      max(e for n, _, e in rows if n not in ("IR solver (defn)", "PMI solver (defn)", "IR (ARC Corpus)", "IR (Waterloo)")))

# --- footnote 3 ---
m = re.search(r"do not appear in the corpus: ([^.]+)\.", flat)
words = [w.strip() for w in m.group(1).split(",")]
print("footnote 3: tokens", len(words), "distinct", len(set(words)))
print("footnote 3: vocabulary ratios:",
      round(6318 / 6329 * 100, 3), round(6319 / 6329 * 100, 3))

# --- bibliography duplicate ---
print("bibliography: 'Question answering as global reasoning over semantic abstractions' occurrences:",
      flat.count("Question answering as global reasoning over semantic abstractions"))

# --- shares ---
print("Mercury share of the whole set:", round(5128 / 7787 * 100, 2))
print("Challenge share of the whole set:", round(2590 / 7787 * 100, 2))
print("Kaggle share check: 43% of 7787 =", round(0.43 * 7787, 1))
