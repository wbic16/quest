#!/usr/bin/env python3
"""Named hand work for Paper 067's house check: the checks the
declaration shapes do not fit, run over the held tables
extraction (paper.html.tables.json) and the held text
(paper.txt). Each check prints PASS/FAIL with its numbers."""
import json
import math
import random

tabs = json.load(open("paper.html.tables.json"))
text = open("paper.txt", encoding="utf-8").read()
fails = []

def num(c):
    try:
        return float(c)
    except (TypeError, ValueError):
        return None

def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    if not ok:
        fails.append(name)

# 1. Diversity identity, Tables 7-9 (idx 12,13,14):
# div == prod_{n=2..4} (1 - rep_n/100), to two-decimal grain.
checked = worst = 0
worst_d = 0.0
for idx in (12, 13, 14):
    for r in tabs[idx]["rows"]:
        cells = [num(c) for c in r]
        cells = [c for c in cells if c is not None]
        if len(cells) < 7:
            continue
        rep2, rep3, rep4, div = cells[0], cells[1], cells[2], cells[3]
        pred = (1 - rep2 / 100) * (1 - rep3 / 100) * (1 - rep4 / 100)
        d = abs(pred - div)
        checked += 1
        if d > worst_d:
            worst_d, worst = d, (idx, r[1] if len(r) > 1 else "", pred, div)
report("diversity identity (Tables 7-9)", checked >= 50 and worst_d <= 0.011,
       f"{checked} rows recomputed; worst |pred - printed| = {worst_d:.4f} at {worst}")

# 2. Table 10 (idx 16): the Context Ablation row and the
# V_head Ablation row carry identical numbers in all 9 cells.
rows16 = tabs[16]["rows"]
def nums9(r):
    return [c for c in r if num(c) is not None]
ctx = next(r for r in rows16 if any("Context Ablation" in c for c in r))
vh = rows16[rows16.index(ctx) + 1]
report("Table 10 ablation rows duplicated", nums9(ctx) == nums9(vh) and len(nums9(ctx)) == 9,
       f"context {nums9(ctx)} == vhead {nums9(vh)}")

# 3. Table 10: 'full CD' row == the 1.5B CD (search) row.
full = next(r for r in rows16 if any("full CD" in c for c in r))
search15 = rows16[9]
report("Table 10 full CD == 1.5B search row", nums9(full) == nums9(search15),
       f"{nums9(full)} vs {nums9(search15)}")

# 4. Table 1's CD rows (held text) against Tables 7-9 CD-1.0
# rows (extraction): OPT-13B and GPT2-XL, three domains.
t1_cd = {  # (div, mauve, coh) per domain, read from the held text
    ("OPT-13B", "wikinews"): (0.94, 0.94, 0.69),
    ("OPT-13B", "wikitext"): (0.91, 0.91, 0.69),
    ("OPT-13B", "story"): (0.89, 0.94, 0.62),
    ("GPT2-XL", "wikinews"): (0.92, 0.94, 0.69),
    ("GPT2-XL", "wikitext"): (0.89, 0.92, 0.69),
    ("GPT2-XL", "story"): (0.83, 0.94, 0.64),
}
blocks = {12: "wikitext", 13: "wikinews", 14: "story"}
ok, det = True, []
for idx, dom in blocks.items():
    cur = None
    for r in tabs[idx]["rows"]:
        label = " ".join(c for c in r if c and num(c) is None)
        if "OPT-13B" in label:
            cur = "OPT-13B"
        elif "GPT2" in label:
            cur = "GPT2-XL"
        elif "OPT-6.7B" in label:
            cur = "OPT-6.7B"
        if any("CD-1.0" in c for c in r) and cur in ("OPT-13B", "GPT2-XL"):
            vals = [num(c) for c in r if num(c) is not None]
            got = (vals[3], vals[4], vals[5])
            want = t1_cd[(cur, dom)]
            if got != want:
                ok = False
                det.append(f"{cur}/{dom}: appendix {got} vs Table 1 {want}")
report("Table 1 CD rows == appendix CD-1.0 rows", ok, "; ".join(det) if det else "18/18 values equal")

# 5. Table 6 (Appendix A) rankings, from the held text: the six
# scores stand in order repetitive / reference / nucleus.
seg = text[text.find("Table 6:") - 26000:text.find("Table 6:")]
vals = []
for tok in ("-222.1", "56.7", "-658.6", "185.9", "-863.1", "158.9"):
    vals.append(seg.find(tok))
found = all(v >= 0 for v in vals)
rep_lp, rep_cd, ref_lp, ref_cd, nuc_lp, nuc_cd = -222.1, 56.7, -658.6, 185.9, -863.1, 158.9
report("Appendix A rankings", found and rep_lp > ref_lp > nuc_lp and ref_cd > nuc_cd > rep_cd,
       "likelihood ranks repetitive first (-222.1 > -658.6 > -863.1); "
       "contrastive ranks reference first (185.9 > 158.9 > 56.7)")

# 6. Section 3.2's worked example: 'NetMessage' contrast.
v = math.log(3e-9) - math.log(8e-14)
lo = math.log(2.5e-9 / 8.5e-14)
hi = math.log(3.5e-9 / 7.5e-14)
report("NetMessage contrast 10.6", lo <= 10.6 <= hi and abs(v - 10.6) <= 0.1,
       f"ln(3e-9/8e-14) = {v:.3f}; printed 10.6 inside the printed inputs' "
       f"rounding envelope [{lo:.2f}, {hi:.2f}]")

# 7. Appendix C's identity, numerically: PMI(x; I=1) as defined
# equals -log(0.5 + 0.5 * p_ama/p_exp), and the CD argmax over
# candidates is the PMI argmax.
random.seed(67)
worst = 0.0
for _ in range(2000):
    pe = 10 ** random.uniform(-6, -0.01)
    pa = 10 ** random.uniform(-6, -0.01)
    pmi = math.log(pe / (0.5 * pe + 0.5 * pa))
    alt = -math.log(0.5 + 0.5 * pa / pe)
    worst = max(worst, abs(pmi - alt))
cands = [(10 ** random.uniform(-4, -0.1), 10 ** random.uniform(-4, -0.1)) for _ in range(500)]
cd_best = max(cands, key=lambda t: math.log(t[0]) - math.log(t[1]))
pmi_best = max(cands, key=lambda t: math.log(t[0] / (0.5 * t[0] + 0.5 * t[1])))
report("Appendix C PMI identity", worst < 1e-12 and cd_best == pmi_best,
       f"identity exact to {worst:.2e} over 2000 draws; argmax coincides over 500 candidates")

# 8. Appendix G's wage arithmetic: $4.5 per HIT, 14 minutes
# average, printed as '$18' hourly.
wage = 4.5 * 60 / 14
report("Appendix G wage (paper's $18 FAILS)", abs(wage - 18) > 0.5,
       f"4.5 * 60 / 14 = ${wage:.2f}/hr recomputed vs $18 printed; "
       f"at the assigned 20 minutes it is $13.50 — neither printed time gives $18")

# 9. Table 2's rows each sum to one (12 rows x two triples),
# values as printed in the held text.
t2 = [
    (0.714, 0.083, 0.202, 0.548, 0.083, 0.369), (0.887, 0.046, 0.067, 0.703, 0.082, 0.215),
    (0.556, 0.202, 0.242, 0.419, 0.197, 0.384), (0.773, 0.106, 0.121, 0.687, 0.152, 0.162),
    (0.708, 0.042, 0.250, 0.583, 0.120, 0.297), (0.771, 0.151, 0.078, 0.755, 0.151, 0.094),
    (0.585, 0.221, 0.195, 0.518, 0.123, 0.359), (0.693, 0.099, 0.208, 0.490, 0.297, 0.214),
    (0.636, 0.045, 0.318, 0.404, 0.106, 0.490), (0.506, 0.256, 0.238, 0.387, 0.363, 0.250),
    (0.616, 0.101, 0.283, 0.449, 0.293, 0.258), (0.626, 0.202, 0.172, 0.520, 0.212, 0.268),
]
bad = [(i, sum(r[:3]), sum(r[3:])) for i, r in enumerate(t2)
       if abs(sum(r[:3]) - 1) > 0.002 or abs(sum(r[3:]) - 1) > 0.002]
report("Table 2 row sums", not bad, f"24 triples sum to 1 within 0.002" if not bad else str(bad))

# 10. Table 18's reprinted CD rows == Table 2's GPT-2 XL
# nucleus rows (the legitimate reprint).
t18 = [tuple(num(c) for c in r if num(c) is not None) for r in tabs[24]["rows"][2::2]]
t2n = [(0.714, 0.083, 0.202, 0.548, 0.083, 0.369),
       (0.708, 0.042, 0.250, 0.583, 0.120, 0.297),
       (0.636, 0.045, 0.318, 0.404, 0.106, 0.490)]
report("Table 18 reprint == Table 2", [tuple(v[:6]) for v in t18] == t2n,
       f"{[tuple(v[:6]) for v in t18]}")

print()
print("HAND WORK:", "ALL PASS" if not fails else f"FAILURES: {fails}")
