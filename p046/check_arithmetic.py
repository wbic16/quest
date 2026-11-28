#!/usr/bin/env python3
"""Paper 046 house check: recompute the printed arithmetic of
Liu, Min & Cheng, arXiv:2602.10229v1 (Latent Thoughts Tuning:
Bridging Context and Reasoning with Fused Information in Latent
Tokens). Values transcribed from the fetched HTML text
(paper.txt); the LT-Tuning rows of Table 1 and the ablation
drops of Table 2 re-verified against the raw HTML (paper.html)
before this script was finalized."""
fails = []
def chk(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not cond:
        fails.append(name)

cols = ["GSM8K-NL", "ASDiv-Aug", "MultiArith", "SVAMP"]
# Table 1: (cells, printed average) per model block
t1 = {
 "1B": {
  "Explicit CoT":  ([14.9, 44.8, 37.8, 22.3], 29.9),
  "Soft-Thinking": ([13.7, 39.3, 32.2, 20.3], 26.4),
  "Coconut":       ([14.6, 42.5, 22.8, 21.0], 25.2),
  "SoftCoT":       ([14.9, 54.1, 38.9, 25.0], 33.2),
  "SemCoT":        ([15.0, 40.0, 33.3, 25.5], 28.5),
  "LT-Tuning":     ([15.8, 53.9, 51.7, 24.3], 36.4),
 },
 "3B": {
  "Explicit CoT":  ([29.5, 69.8, 57.2, 45.7], 50.5),
  "Soft-Thinking": ([24.2, 70.3, 46.1, 43.7], 44.5),
  "Coconut":       ([31.8, 61.9, 63.3, 44.0], 50.3),
  "SoftCoT":       ([26.9, 55.5, 57.8, 34.5], 43.7),
  "SemCoT":        ([16.0, 52.5, 32.7, 31.5], 33.2),
  "LT-Tuning":     ([32.1, 67.2, 64.4, 45.7], 52.4),
 },
 "8B": {
  "Explicit CoT":  ([49.5, 69.6, 78.3, 49.3], 61.7),
  "Soft-Thinking": ([53.1, 74.9, 85.0, 51.0], 66.0),
  "Coconut":       ([32.7, 38.8, 51.7, 43.0], 41.5),
  "SoftCoT":       ([36.8, 46.2, 74.4, 40.0], 46.1),
  "SemCoT":        ([21.5, 77.0, 67.8, 46.5], 53.2),
  "LT-Tuning":     ([58.1, 72.2, 92.8, 52.3], 68.8),
  "LT-Tuning + Adapter": ([58.5, 70.7, 96.1, 55.7], 70.3),
 },
}
# A printed row average is consistent if it lies within 0.10 of the
# mean of the printed cells (cell rounding +-0.05 plus average
# rounding +-0.05).
for scale, rows in t1.items():
    for name, (cells, avg) in rows.items():
        m = sum(cells) / 4
        chk(f"T1 avg {scale} {name}", abs(m - avg) <= 0.10,
            f"cells mean {m:.3f} vs printed {avg}")

# Section 5.3: LT-Tuning holds the best printed average at every
# scale, against the baseline rows (the adapter row is the method's
# own variant, checked separately through its gain annotations)
for scale in ["1B", "3B", "8B"]:
    rows = t1[scale]
    best_base = max(v[1] for k, v in rows.items() if not k.startswith("LT-Tuning"))
    chk(f"S5.3 best average {scale} is LT-Tuning's",
        rows["LT-Tuning"][1] > best_base,
        f"LT {rows['LT-Tuning'][1]} vs best baseline {best_base}")

# Table 1 gain annotations: LT cell minus best baseline cell, per column
ann = [  # (scale, row, col_idx, printed gain)
 ("1B", "LT-Tuning", 0, 0.8), ("1B", "LT-Tuning", 2, 12.8), ("1B", "LT-Tuning", 4, 3.2),
 ("3B", "LT-Tuning", 0, 0.3), ("3B", "LT-Tuning", 2, 1.1), ("3B", "LT-Tuning", 4, 1.9),
 ("8B", "LT-Tuning + Adapter", 0, 5.4), ("8B", "LT-Tuning + Adapter", 2, 11.1),
 ("8B", "LT-Tuning + Adapter", 3, 4.7), ("8B", "LT-Tuning + Adapter", 4, 4.3),
]
for scale, row, ci, printed in ann:
    rows = t1[scale]
    if ci < 4:
        val = rows[row][0][ci]
        base = max(v[0][ci] for k, v in rows.items() if not k.startswith("LT-Tuning"))
    else:
        val = rows[row][1]
        base = max(v[1] for k, v in rows.items() if not k.startswith("LT-Tuning"))
    gain = val - base
    chk(f"T1 gain {scale} {row} {'avg' if ci == 4 else cols[ci]}",
        abs(gain - printed) <= 0.051, f"computed {gain:+.1f} vs printed +{printed}")

# Introduction: 'up to a 4.3% average improvement over the strongest
# prior method' -- points reading: adapter average minus the best
# baseline average at 8B (Soft-Thinking 66.0)
gain43 = t1["8B"]["LT-Tuning + Adapter"][1] - t1["8B"]["Soft-Thinking"][1]
chk("Intro 'up to 4.3' as points", abs(gain43 - 4.3) <= 0.051, f"{gain43:+.1f} points")
print(f"     (relative reading: {100 * gain43 / 66.0:.2f}%)")

# Section 5.3 Coconut scaling quotes
chk("S5.3 Coconut 3B average 50.3", t1["3B"]["Coconut"][1] == 50.3)
chk("S5.3 Coconut 8B average 41.5", t1["8B"]["Coconut"][1] == 41.5)
ratio = t1["8B"]["LT-Tuning"][1] / t1["8B"]["Coconut"][1]
chk("S5.3 'nearly double Coconut' at 8B", ratio >= 1.9,
    f"68.8 / 41.5 = {ratio:.2f}x")

# Section 5.3 adapter MultiArith quote: 92.8 -> 96.1
chk("S5.3 adapter MultiArith 92.8 -> 96.1",
    t1["8B"]["LT-Tuning"][0][2] == 92.8 and t1["8B"]["LT-Tuning + Adapter"][0][2] == 96.1)

# Section 5.3 SemCoT sentence: 'achieves 73.5% on ASDiv-Aug but
# collapses to 6.6% on MultiArith for the 3B model'
sem3 = t1["3B"]["SemCoT"][0]
chk("S5.3 SemCoT 3B ASDiv-Aug is 73.5", sem3[1] == 73.5, f"Table 1 prints {sem3[1]}")
chk("S5.3 SemCoT 3B MultiArith is 6.6", sem3[2] == 6.6, f"Table 1 prints {sem3[2]}")
allt1 = [c for rows in t1.values() for v in rows.values() for c in v[0]]
print(f"     73.5 anywhere in Table 1 cells: {73.5 in allt1}; 6.6 anywhere: {6.6 in allt1}")

# Table 2 ablations: (cells, printed average, printed drop or None)
t2 = {
 "3B": {
  "LT-Tuning":     ([32.1, 67.2, 64.4, 45.7], 52.4, None),
  "w/o Stage 2":   ([29.3, 63.0, 60.0, 41.7], 48.5, -3.9),
  "w/o Stage 3":   ([31.2, 52.8, 56.1, 37.3], 44.4, -8.0),
  "w/o Latent":    ([26.0, 55.0, 51.1, 32.3], 41.1, -11.3),
  "w/o TT-Latent": ([24.9, 62.0, 42.8, 43.3], 43.3, -9.1),
 },
 "8B": {
  "LT-Tuning":     ([58.1, 72.2, 92.8, 52.3], 68.8, None),
  "w/o Stage 2":   ([51.4, 62.0, 88.3, 46.7], 62.1, -6.7),
  "w/o Stage 3":   ([33.7, 36.5, 82.2, 28.7], 45.3, -23.5),
  "w/o Latent":    ([49.7, 58.7, 93.3, 44.7], 61.6, -7.2),
  "w/o TT-Latent": ([52.4, 55.0, 87.8, 54.0], 62.3, -6.5),
 },
}
for scale, rows in t2.items():
    full = rows["LT-Tuning"][1]
    chk(f"T2 {scale} LT row equals T1 row",
        rows["LT-Tuning"][0] == t1[scale]["LT-Tuning"][0])
    for name, (cells, avg, drop) in rows.items():
        m = sum(cells) / 4
        chk(f"T2 avg {scale} {name}", abs(m - avg) <= 0.10,
            f"cells mean {m:.3f} vs printed {avg}")
        if drop is not None:
            d = avg - full
            chk(f"T2 drop {scale} {name}", abs(d - drop) <= 0.051,
                f"computed {d:+.1f} vs printed {drop:+.1f}")
# Section 5.4: at 8B, w/o Latent (61.6) outperforms w/o Stage 3 (45.3)
chk("S5.4 8B w/o Latent > w/o Stage 3",
    t2["8B"]["w/o Latent"][1] > t2["8B"]["w/o Stage 3"][1],
    f"{t2['8B']['w/o Latent'][1]} vs {t2['8B']['w/o Stage 3'][1]}")
# Section 5.4: largest 3B drop is w/o Latent; largest 8B drop is w/o Stage 3
d3 = {k: v[2] for k, v in t2["3B"].items() if v[2] is not None}
d8 = {k: v[2] for k, v in t2["8B"].items() if v[2] is not None}
chk("S5.4 3B largest drop is w/o Latent", min(d3, key=d3.get) == "w/o Latent")
chk("S5.4 8B largest drop is w/o Stage 3", min(d8, key=d8.get) == "w/o Stage 3")

# Table 6 (layer selection, Llama-3.1-8B): (cells, printed average)
t6 = {
 "Layer-1": ([58.1, 72.2, 92.8, 52.3], 68.8),
 "Layer-2": ([56.6, 69.8, 93.9, 54.0], 68.5),
 "Layer-3": ([57.8, 49.3, 89.4, 40.0], 59.1),
}
for name, (cells, avg) in t6.items():
    m = sum(cells) / 4
    chk(f"T6 avg {name}", abs(m - avg) <= 0.10, f"cells mean {m:.3f} vs printed {avg}")
chk("T6 Layer-1 row equals T1 8B LT-Tuning row", t6["Layer-1"][0] == t1["8B"]["LT-Tuning"][0])
chk("T6 best average is Layer-1 (last layer)",
    max(v[1] for v in t6.values()) == t6["Layer-1"][1])

# Appendix F: the printed <<expr=result>> annotations of the five
# qualitative examples, transcribed from the held text. Arithmetic
# only; the CoT side's reasoning errors are semantic except Ex.4.
def ev(expr):
    return eval(expr, {"__builtins__": {}}, {})
traces = {
 "Ex1 CoT": [("46-6", 40), ("3000*40", 120000), ("120000*2", 240000)],
 "Ex1 LT":  [("46-6", 40), ("1/2*40", 20), ("3000*20", 60000), ("46+20", 66), ("60000*2", 120000)],
 "Ex2 CoT": [("60/3", 20), ("20/2", 10), ("20+10", 30), ("20*2", 40), ("30+40", 70)],
 "Ex2 LT":  [("60/3", 20), ("20*2", 40), ("20*4", 80), ("40*2", 80), ("80+80", 160)],
 "Ex3 CoT": [("7/2", 3.50), ("2+3.5", 5.50), ("5.5+5.5", 11), ("11/2", 5.50)],
 "Ex3 LT":  [("2/2", 1), ("7-2-1", 4), ("4/2", 2)],
 "Ex4 CoT": [("25-1-20*.01-2", 2)],
 "Ex4 LT":  [("25*20*.01", 5), ("5+1+2", 8), ("25-8", 17)],
 "Ex5 CoT": [("210/7", 30), ("6+30", 36), ("36/36", 1)],
 "Ex5 LT":  [("7*6", 42), ("210/42", 5)],
}
for name, steps in traces.items():
    for expr, printed in steps:
        got = ev(expr)
        chk(f"F {name} <<{expr}={printed}>>", abs(got - printed) < 1e-9,
            f"evaluates to {got}")
# The five LT-Tuning final answers are the correct answers to the
# five word problems (verified by hand against the questions).
lt_answers = {"Ex1": 120000, "Ex2": 160, "Ex3": 2, "Ex4": 17, "Ex5": 5}
print(f"     LT final answers as printed: {lt_answers} (each re-derived by hand: correct)")

print()
print(f"TOTAL FAILS: {len(fails)}")
for f in fails:
    print("FAIL:", f)
