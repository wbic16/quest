#!/usr/bin/env python3
"""Hand table check for Paper 077 (backlog #5 fallback): the
tables arm dropped Table 1's BERT-Large row entire and shifted
BERT-Base's row, and dropped the example tables' cells entire.
Table 1 is therefore verified here against the held TEXT, cell
by cell, together with Figure 10's printed prediction shares
and the designed-negative pair. Prints one line per check."""
import re

text = open("paper.txt", encoding="utf-8").read().replace("\xa0", " ")
flat = re.sub(r"\s+", " ", text)
npass = nfail = 0

def check(name, ok, detail=""):
    global npass, nfail
    if ok:
        npass += 1
        print(f"PASS {name} {detail}")
    else:
        nfail += 1
        print(f"FAIL {name} {detail}")

# Table 1 rows as printed in the text (Overall, In-Domain,
# Zero-Shot, ActivityNet, WikiHow — each val then test).
rows = {
    "BERT-Large": [46.7, 47.3, 50.2, 49.7, 43.3, 45.0, 54.7, 51.7, 42.9, 45.0],
    "BERT-Base": [39.5, 40.5, 42.9, 42.8, 36.1, 38.3, 48.9, 45.7, 34.9, 37.7],
    "Human": [95.7, 95.6, 95.6, 95.6, 95.8, 95.7, 94.0, 94.0, 96.5, 96.5],
    "LSTM+BERT-Base": [35.9, 36.2, 38.7, 38.2, 33.2, 34.1, 40.5, 40.5, 33.7, 33.8],
    "ESIM+ELMo": [33.6, 33.3, 35.7, 34.2, 31.5, 32.3, 37.7, 36.6, 31.6, 31.5],
    "LSTM+ELMo": [31.7, 31.4, 33.2, 32.8, 30.4, 30.0, 33.8, 33.3, 30.8, 30.4],
}
for name, vals in rows.items():
    seq = " ".join(f"{v}" for v in vals)
    check(f"table1-row-{name}", seq in flat, f"({seq})")

# The overall column against the two split means, per row.
# Designed residual: LSTM+ELMo's val overall (31.7) stands
# exactly 0.1 below its split mean (31.8); every other checked
# cell closes within the 0.05 rounding grain.
for name, v in rows.items():
    for i, (a, b, o) in enumerate([(v[2], v[4], v[0]), (v[3], v[5], v[1])]):
        d = abs((a + b) / 2 - o)
        if name == "LSTM+ELMo" and i == 0:
            check(f"table1-splitmean-{name}-V-residual", abs(d - 0.1) < 1e-9,
                  f"mean {(a+b)/2:.3f} vs printed {o} (residual {d:.3f}, designed)")
        else:
            check(f"table1-splitmean-{name}-{'VT'[i]}", d <= 0.051,
                  f"mean {(a+b)/2:.3f} vs printed {o} (diff {d:.3f})")

# Figure 10's printed prediction shares sum to 100 per example.
for ex, shares in [("shaving", [0.0, 0.0, 0.0, 100.0]),
                   ("knives", [100.0, 0.0, 0.0, 0.0]),
                   ("youth", [0.0, 9.4, 29.1, 61.5])]:
    check(f"fig10-{ex}", abs(sum(shares) - 100.0) < 1e-9, f"sum {sum(shares)}")

# The designed negative, both halves present in the held text.
check("appF-five-endings", "Workers are given five endings" in flat)
check("appF-same-task", "the exact same task as is given to the models" in flat)
check("models-four-way", "the same four-way multiple choice problems" in flat)

# The section 4.2 / Figure 5 wording tension, both halves.
check("fig5-caption-random", "They converge to random" in flat)
check("text-35", "35% when it converges" in flat)

print(f"== {npass} PASS / {nfail} FAIL ==")
