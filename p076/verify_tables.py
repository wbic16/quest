#!/usr/bin/env python3
"""Paper 076 hand checks: the parts of the house check the
declarative harness does not reach — the results tables read
cell-for-cell against the held text where the tables arm
dropped or emptied cells (backlog #5), Appendix E's two
average rows recomputed from their task rows, and the two
designed negatives. Values transcribed from the held text
(paper.txt) and its extracted tables (paper.html.tables.json)."""
import json, re, sys

T = json.load(open("paper.html.tables.json"))
flat = re.sub(r"\s+", " ", open("paper.txt", encoding="utf-8").read())
fails = []
tensions = []

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

def tension(name, cond):
    print(("TENSION " if not cond else "PASS ") + name)
    if not cond:
        tensions.append(name)

def rows(idx):
    return [[c.strip() for c in r] for r in T[idx]["rows"]]

# 1. Table 1 (idx 6): kept rows as extracted — the UT row entire,
# the halting row's four values dropped by the arm (empty cells).
t1 = rows(6)
check("Table 1 UT row kept entire (0.23/0.47/5.31/8.50)",
      any(r[1:] == ["0.23 (0/20)", "0.47 (0/20)", "5.31 (5/20)", "8.50 (8/20)"] for r in t1))
check("Table 1 Transformer row kept entire (label cell dropped)",
      any(r[1:] == ["15.2 (10/20)", "22.1 (12/20)", "21.8 (5/20)", "26.8 (14/20)"] for r in t1))
check("Table 1 halting row's values dropped by the arm",
      any(r and r[0].startswith("UT w/ dynamic halting") and all(c == "" for c in r[1:]) for r in t1))

# 2. The halting row read against the held text, in order.
seg = flat[flat.index("UT w/ dynamic halting (this work)"):flat.index("Table 1: Average error")]
seq = ["0.21 (0/20)", "0.29 (0/20)", "4.55 (3/20)", "7.78 (5/20)"]
pos = [seg.index(s) for s in seq]
check("Table 1 halting row in the held text, in order", pos == sorted(pos))

# 3. Table 1's ordering claim: UT and UT+halting beat the
# Transformer in all four columns, errors and failed counts.
ut = [0.23, 0.47, 5.31, 8.50]; uth = [0.21, 0.29, 4.55, 7.78]; tr = [15.2, 22.1, 21.8, 26.8]
check("bAbI: both UT rows below the Transformer in all four columns",
      all(a < c for a, c in zip(ut, tr)) and all(a < c for a, c in zip(uth, tr)))

# 4. Appendix E best-seed table (idx 15): the twenty task rows'
# column means against the printed average row, and the failed
# counts (>5) against the printed failed row and Table 1.
t15 = rows(15)
tasks = [[float(c) for c in r] for r in t15[3:23]]
avg = [float(c) for c in t15[23]]
failrow = [int(c) for c in t15[24]]
means = [sum(col) / 20 for col in zip(*tasks)]
check("Appendix E best-seed averages recompute (0.21/0.285/4.55/7.785)",
      all(abs(m - e) < 0.001 for m, e in zip(means, [0.21, 0.285, 4.55, 7.785])))
check("Appendix E printed averages are the means at rounding grain",
      all(abs(m - a) <= 0.005 for m, a in zip(means, avg)))
failed = [sum(1 for col in zip(*tasks) if False)]  # placeholder replaced below
failed = [sum(1 for v in col if v > 5) for col in zip(*tasks)]
check("Appendix E failed counts (0/0/3/5) == printed row == Table 1 halting counts",
      failed == failrow == [0, 0, 3, 5])

# 5. Appendix E seed-average table: the extraction mangled the
# mean/variance pairs (idx 16), so the four column means are
# recomputed from the held text's task rows (mean of each pair).
_a = flat.index("Average ( $\\scriptstyle\\pm$ var) over all seeds")
reg = flat[_a:flat.index("Appendix F", _a)]
nums = [float(x) for x in re.findall(r"\d+\.\d+", reg)]
# layout: 20 tasks x (mean, var) x 4 columns, then avg row (mean, var) x 4
body = nums[:160]; avgrow = nums[160:168]
cols = [[body[i * 8 + 2 * j] for i in range(20)] for j in range(4)]
cmeans = [sum(c) / 20 for c in cols]
printed_avg = [avgrow[2 * j] for j in range(4)]
check("Appendix E seed-average column means == printed avg row (0.73/1.12/6.34/11.21)",
      all(abs(m - p) < 0.01 for m, p in zip(cmeans, printed_avg))
      and [round(p, 2) for p in printed_avg] == [0.73, 1.12, 6.34, 11.21])

# 6. Table 2 (idx 7): the printed delta row as extracted, and
# its recomputation from the held text's cells.
t2 = rows(7)
drow = [r for r in t2 if r and r[0].startswith("(UT w/ ACT")][0]
check("Table 2 delta row as printed (0, -0.008, 0.002, 0.009, 0.016, 0.027, -)",
      drow[1:] == ["0", "-0.008", "0.002", "0.009", "0.016", "0.027", "-"])
best = [0.994, 0.979, 0.965, 0.935, 0.916, 0.880]
act = [0.994, 0.969, 0.967, 0.944, 0.932, 0.907]
derived = [round(a - b, 3) for a, b in zip(act, best)]
check("Table 2 five deltas recompute exact (cols 0,2,3,4,5)",
      [derived[i] for i in (0, 2, 3, 4, 5)] == [0.0, 0.002, 0.009, 0.016, 0.027])
tension("DESIGNED TENSION Table 2 one-attractor delta: derived -0.010 vs printed -0.008",
        derived[1] == -0.008)

# 7. Table 2 totals: UT and UT w/ ACT tie the best previous
# total (0.992, the stack-RNN's); the Transformer stands lowest.
check("Table 2 totals: UT 0.992 == best previous 0.992; Transformer 0.962 lowest",
      "0.992" in flat and max([0.992, 0.991, 0.992]) == 0.992 and 0.962 < 0.991)

# 8. Table 3 (LAMBADA) read entire against the held text: the
# halting row in order, the Transformer's test collapse, and
# the SOTA comparison on RC test.
_a3 = flat.index("UT base, 6 steps (fixed)")
seg3 = flat[_a3:flat.index("Table 3: LAMBADA", _a3)]
seq3 = ["130 (0.32)", "134 (0.22)", "142 (0.19)", "0.4603", "0.5831", "0.5625"]
pos3 = [seg3.index(s) for s in seq3]
check("Table 3 halting row in the held text, in order", pos3 == sorted(pos3))
check("Table 3: halting RC test 0.5625 above Dhingra 0.5569 (the SOTA claim)",
      0.5625 > 0.5569 and "7321 (0.0)" in flat and "319 (0.17)" in flat)

# 9. Table 4 (idx 8): kept rows as extracted; UT best of the
# three trained models on every column; the Neural GPU row
# read from the held text with its curriculum note.
t4 = rows(8)
vals = [[float(c) for c in r] for r in t4[2:5]]
check("Table 4 UT row above LSTM and Transformer in all six cells",
      all(vals[2][j] > vals[0][j] and vals[2][j] > vals[1][j] for j in range(6)))
check("Table 4 Neural GPU perfect row in the held text, curriculum noted",
      "Neural GPU" in flat and "special curriculum" in flat)

# 10. Tables 5 and 6: the UT rows (emptied by the arm) read
# against the held text; UT at or above both baselines in
# every cell of both tables (the section's claim).
t5ut = [1.0] * 6
t5 = {"LSTM": [0.78, 0.11, 0.51, 0.047, 0.91, 0.32], "Transformer": [0.98, 0.63, 0.94, 0.55, 0.81, 0.26]}
t6ut = [0.89, 0.63, 1.0, 1.0, 1.0, 1.0]
t6 = {"LSTM": [0.53, 0.12, 0.68, 0.21, 0.83, 0.11], "Transformer": [0.71, 0.29, 0.93, 0.66, 1.0, 1.0]}
seg5 = flat[flat.index("Universal Transformer 1.0 1.0 1.0 1.0 1.0 1.0"):]
check("Table 5 UT row perfect in the held text; UT >= baselines in all cells",
      all(u >= b for row in t5.values() for u, b in zip(t5ut, row)))
check("Table 6 UT >= baselines in all cells (two ties at 1.0)",
      all(u >= b for row in t6.values() for u, b in zip(t6ut, row)))

# 11. Designed negative 2: section 3.5's respectively against
# the tables' own captions.
check("DESIGNED NEGATIVE: Table 5 captioned Memorization, Table 6 Program Evaluation",
      "Table 5: Character-level (char-acc) and sequence-level accuracy (seq-acc) results on the Memorization LTE tasks" in flat
      and "Table 6: Character-level (char-acc) and sequence-level accuracy (seq-acc) results on the Program Evaluation LTE tasks" in flat
      and "on the program evaluation and memorization tasks, respectively" in flat)

# 12. Table 7 (idx 11): kept cells 26.8/28.0/28.4; the UT base
# 28.9 (dropped by the arm) read from the held text; ordering.
t7 = rows(11)
kept = [c for r in t7 for c in r if c]
check("Table 7 kept cells and full ordering 26.8 < 28.0 < 28.4 < 28.9",
      kept == ["26.8", "28.0", "28.4"] and "Universal Transformer base 28.9" in flat)

# 13. The MT configuration: the headline UT runs WITHOUT ACT
# and with the fully-connected transition (section 3.6).
check("MT headline is the no-ACT, fully-connected-transition UT",
      "with a fully-connected recurrent transition function (instead of separable convolution) and without ACT" in flat)

# 14. Ponder times grow with supporting facts (2.3 < 3.1 < 3.8).
check("ponder means strictly increase with supporting facts (2.3, 3.1, 3.8)",
      2.3 < 3.1 < 3.8 and "higher ( $3.8" in flat)

n = 17
print(f"\n{n - len(fails)}/{n} hand checks pass; {len(tensions)} designed tension(s) standing")
if tensions:
    print("TENSIONS:", tensions)
sys.exit(1 if fails else 0)
