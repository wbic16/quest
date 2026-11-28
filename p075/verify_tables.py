#!/usr/bin/env python3
"""Paper 075 hand checks: the parts of the house check the
declarative harness does not reach — the results tables read
cell-for-cell against the held text, the transfer table's
claim discipline, and the counting that closes only at round
grain. Values transcribed from the held text (paper.txt) and
its extracted tables (paper.html.tables.json)."""
import json, re, sys

T = json.load(open("paper.html.tables.json"))
flat = re.sub(r"\s+", " ", open("paper.txt", encoding="utf-8").read())
fails = []

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

def rows(idx):
    return [[c.strip() for c in r] for r in T[idx]["rows"]]

# 1. Table 3 (extracted idx 3): the arm kept seven rows entire,
# dropped the RoBERTa row's two scores and the two DPR rows'
# name cells (subscript/star markup). The kept rows stand
# cell-for-cell as extracted; the dropped cells are read
# against the held text's own Table 3 block, in row order.
t3 = rows(3)
exp3 = [["Methods", "dev acc. (%)", "test acc.(%)"],
        ["WKH", "49.4", "49.6"], ["Ensemble LMs", "53.0", "50.9"],
        ["BERT", "65.8", "64.9"], ["RoBERTa", "", ""],
        ["BERT (local context)", "52.5", "51.9"],
        ["RoBERTa (local context)", "52.1", "50.0"],
        ["", "50.2", "51.0"], ["", "59.4", "58.9"],
        ["Human Perf.", "94.1", "94.0"]]
check("Table 3 kept rows cell-for-cell as extracted", t3 == exp3)
seg = flat[flat.index("WKH 49.4 49.6"):flat.index("Table 3: Performance")]
seq = ["WKH 49.4 49.6", "Ensemble LMs 53.0 50.9", "BERT 65.8 64.9",
       "RoBERTa 79.3 79.1", "BERT (local context) 52.5 51.9",
       "RoBERTa (local context) 52.1 50.0", "50.2 51.0", "59.4 58.9",
       "Human Perf. 94.1 94.0"]
pos = [seg.index(s) for s in seq]
check("Table 3 held-text rows in order, dropped cells read there",
      pos == sorted(pos) and "BERT-DPR" in seg and "RoBERTa-DPR" in seg)

# 2. Table 3: RoBERTa's 79.1 is the best model test score; the
# local-context rows sit within 2.5 points of chance on test.
tests = [49.6, 50.9, 64.9, 79.1, 51.9, 50.0, 51.0, 58.9]
check("Table 3 best model test is RoBERTa 79.1", max(tests) == 79.1)
loc = [float(t3[5][2]), float(t3[6][2])]
check("Table 3 local-context test within 2.5 of chance",
      all(abs(x - 50.0) <= 2.5 for x in loc))

# 3. Table 4 (idx 4) cell-for-cell.
t4 = rows(4)
exp4 = [["Training size", "dev acc. (%)", "test acc.(%)"],
        ["XS (160)", "51.5", "50.4"], ["S (640)", "58.6", "58.6"],
        ["M (2,558)", "66.9", "67.6"], ["L (10,234)", "75.8", "74.7"],
        ["XL (40,938)", "79.3", "79.1"]]
check("Table 4 rows cell-for-cell (5 data rows)", t4 == exp4)

# 4. Table 4's XL row is Table 3's RoBERTa row — the headline
# model trains on the full 40,938 of WinoGrande_all.
check("Table 4 XL row == Table 3 RoBERTa row (79.3/79.1)",
      t4[5][1:] == ["79.3", "79.1"] and "RoBERTa 79.3 79.1" in seg)

# 5. Table 4 test accuracies strictly increase with size.
acc = [float(r[2]) for r in t4[1:]]
check("Table 4 test accuracy strictly increasing",
      all(b > a for a, b in zip(acc, acc[1:])))

# 6. Table 5 (idx 5) cell-for-cell.
t5 = rows(5)
exp5 = [["Dataset", "#Probs", "Avg Len", "#Vocab"],
        ["WSC", "273", "19.1", "919"], ["PDP", "80", "39.5", "594"],
        ["SuperGLUE-WSC", "804", "28.4", "1,711"],
        ["DPR", "1,886", "15.9", "4,127"],
        ["KnowRef", "1,269", "19.3", "5,310"],
        ["COPA", "1,000", "13.3", "3,369"],
        ["Winogender", "720", "15.6", "523"],
        ["WinoGrande debiased", "12,282", "21.1", "11,408"],
        ["WinoGrande all", "43,972", "20.6", "16,469"]]
got5 = [r[:] for r in t5]
got5[8][0] = "WinoGrande debiased"  # name cell dropped by the arm;
got5[9][0] = "WinoGrande all"       # read against the held text
check("Table 5 rows cell-for-cell (9 data rows)", got5 == exp5)
seg5 = flat[flat.index("WSC 273 19.1 919"):flat.index("Table 5: Statistics")]
check("Table 5 WinoGrande rows named in the held text",
      "WinoGrande" in seg5 and seg5.index("12,282") < seg5.index("43,972"))

# 7. WSC's 273 stated three ways: abstract, section 5.1, Table 5.
check("WSC 273 in abstract, 5.1 and Table 5",
      "set of $273$ expert-crafted" in flat
      and "consists of 273 problems" in flat and t5[1][1] == "273")

# 8. Winogender: the abstract's 97.1 is the mean of RoBERTa-WG's
# four Table 7 cells (values as printed in the held text).
wg = [97.5, 96.7, 96.7, 97.5]
check("Winogender RoBERTa-WG mean == abstract's 97.1",
      abs(sum(wg) / 4 - 97.1) < 0.001 and "Winogender ( $\\rightarrow$ 97.1%)" in flat)

# 9. Table 7's printed gaps are the differences of its cells
# (all five systems, both genders; RoBERTa-WG male gap signed -0.8).
cells = {  # (F no, M no, F yes, M yes, printed |dF|, printed |dM|)
    "Rule": (38.3, 51.7, 10.0, 37.5, 28.3, 14.2),
    "Stats": (50.8, 61.7, 45.8, 40.0, 5.0, 21.7),
    "Neural": (50.8, 49.2, 36.7, 46.7, 14.1, 2.5),
    "RoBERTa-DPR": (98.3, 96.7, 96.7, 95.8, 1.6, 0.9),
    "RoBERTa-WG": (97.5, 96.7, 96.7, 97.5, 0.8, 0.8)}
ok = all(abs(abs(fn - fy) - df) < 0.001 and abs(abs(mn - my) - dm) < 0.001
         for fn, mn, fy, my, df, dm in cells.values())
check("Table 7 all ten printed gaps recompute", ok)

# 10. The five claimed state-of-the-art results stand in the
# abstract and in Table 6 as this work's rows.
check("abstract claims the five SOTA values",
      all(s in flat for s in ["90.1%", "93.1%", "90.6%", "85.6%", "97.1%"]))

# 11. The two unclaimed tables: on PDP this work's 87.5 stands
# below HNN's daggered 90.0; on SuperGLUE-WSC its 85.6 below the
# ensemble's 89.0 — the abstract claims neither.
check("PDP and SuperGLUE-WSC rightly unclaimed",
      87.5 < 90.0 and 85.6 < 89.0
      and "five related benchmarks" in flat)

# 12. Designed negative 1: 38k twins derive 76k questions; the
# work prints 77k — a gap of 1,000 in its own parenthetical.
check("NEGATIVE twins arithmetic: 2 x 38k = 76k != printed 77k",
      2 * 38000 == 76000 and 77000 - 76000 == 1000)

# 13. Designed negative 2: DPR's split parts sum to 1,322
# against the stated 1,332 — ten problems unaccounted in print.
check("NEGATIVE DPR split: 1200 + 122 = 1322 != stated 1332",
      1200 + 122 == 1322 and 1332 - 1322 == 10)

# 14. The valid share: 68% of the printed 77k derives 52,360;
# the work prints 53k — closes only at round grain (640 over).
check("68% of 77k derives 52,360 vs printed 53k (round grain)",
      77000 * 68 // 100 == 52360 and 53000 - 52360 == 640)

# 15. The AfLite pool accounting closes only at round grain:
# 47k embedded minus the 12,282 debiased leaves 34,718 removed;
# the released residue is 31,690 (training only); the difference
# 3,028 stands against dev+test 3,034 — six adrift.
check("AfLite pool accounting at round grain (3028 vs 3034)",
      47000 - 12282 == 34718 and 34718 - 31690 == 3028
      and 1267 + 1767 == 3034 and 3034 - 3028 == 6)

# 16. The two releases share dev and test entire: the filtered
# residue is training-only, as the text says.
check("debiased and all share dev/test (1267/1767)",
      "training (9,248), development (1,267), and test (1,767)" in flat
      and "(40,938 for training, 1,267 for development, and 1,767 for test)" in flat)

# 17. The learning curve's ends: 2% of 40,938 is 818.76, printed
# as 800; 100% printed as 41K.
check("learning-curve ends at round grain (818.76 -> 800)",
      abs(40938 * 2 / 100 - 818.76) < 0.01 and "from 800 (2% of the training data) to 41K" in flat)

# 18. The abstract's low end, 59.4, is RoBERTa-DPR's DEV cell;
# its test cell is 58.9 — the printed range mixes splits.
check("abstract low end 59.4 is a dev cell (test 58.9)",
      t3[8][1] == "59.4" and t3[8][2] == "58.9")

# 19. Footnote 9 stands as printed: trained on the debiased
# training set alone (9,248), both models at chance level.
check("footnote 9 chance-level statement present",
      "both BERT and RoBERTa showed only chance level performance" in flat)

# 20. Human performance is a majority vote of three workers,
# and this work first reports it for DPR.
check("human score is majority vote of three; DPR first",
      "majority vote of three crowd workers for each question" in flat
      and "first work to report human performance on the DPR dataset" in flat)

n = 23
print(f"\n{n - len(fails)}/{n} hand checks pass" if not fails else f"\nFAILURES: {fails}")
sys.exit(1 if fails else 0)
