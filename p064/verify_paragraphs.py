#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 064 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v78 (after Paper 064, 2026-11-25)"),
    ("E2 narrative append", "The looped transformer taken as a scaling dimension and its yield audited in two currencies"),
    ("E3 source index", "Paper 064 — Zhu et al., 'Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws', arXiv:2506.18233v3 — Chapter 82."),
    ("E4 ledger", "Paper 064 (Zhu et al., virtual logical depth for scaling laws) entered four concepts"),
    ("E5 concept map count", "CLUSTERS (820 canonical concepts after Paper 064)"),
    ("E6 AT extension", "Paper 064 extends the cluster (Chapter 82): 1.2.817 virtual logical depth"),
    ("E6b standoff in map", "weighs cluster J at 82.2.2 — not joined, the work's verdicts spent at grading — and states the split at 1.2.819"),
    ("E8 machines", "Paper 064's machines (Chapter 82): the VLD scaling machine"),
    ("E9 tally", "After Paper 064: 250 state machines are held (213 stated, 37 inferred)."),
    ("E10 reference append", "Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin, 'Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws', arXiv:2506.18233v3 — Chapter 82."),
    ("E11 standoff count", "and so on to 82.3.1 — 81 of them"),
    ("E12 path", "Paper 064 — Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin), filed as Chapter 82: cluster AT extended to eighteen papers"),
    ("E12b path NEXT", "the concept trigger of 820 canonical concepts stands reached by this filing, at 820 exactly; questions stand open at Q294."),
    ("E13 researchers", "PAPER 064 — Ruike Zhu, Hanwen Zhang, Kevin Li, Tianyu Shi, Yiqun Duan, Chi Wang, Tianyi Zhou, Arindam Banerjee, Zengyi Qin (nine authors; all nine new to the book)"),
    ("E14 count line", "THE COUNT: 332 named researchers and six companies — 293 across the 64 papers"),
    ("E15a checks count", "72 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060, 061, 062, 063 and 064, Studies"),
    ("E16 detection", "Paper 064 (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin, virtual logical depth): no evidence found of use without naming"),
    ("E18 drawing", "Paper 064 — the page read twice."),
    ("chapter heading", "# Chapter 82 — Paper 064: Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws (Zhu et al.)"),
    ("ch82 82.1.2", "# 82.1.2 — State machines"),
    ("ch82 82.1.3", "# 82.1.3 — The house check"),
    ("ch82 82.1.4", "# 82.1.4 — Caveats"),
    ("ch82 82.1.5", "# 82.1.5 — Open questions, novelty"),
    ("ch82 82.1.6", "# 82.1.6 — Author check #72"),
    ("ch82 82.2.1", "# 82.2.1 — Synthesis: what the loop buys"),
    ("ch82 82.2.2", "# 82.2.2 — Cluster placement"),
    ("ch82 82.3.1", "# 82.3.1 — References"),
    ("c817", "# 1.2.817 — virtual logical depth"),
    ("c818", "# 1.2.818 — the reuse patterns"),
    ("c819", "# 1.2.819 — the capacity–reasoning split"),
    ("c820", "# 1.2.820 — the absorbed-entropy measure"),
    ("house check count", "forty-two declarations, forty-two pass"),
    ("parser rule", "the harness's arith parser is positional"),
    ("Q291", "Q291, THE FIXED-POINT QUESTION"),
    ("Q292", "Q292, THE PLACEMENT QUESTION"),
    ("Q293", "Q293, THE MEASURE QUESTION"),
    ("Q294", "Q294, THE TRANSFER QUESTION"),
    ("J holding", "1.2.716 remains J's only resident"),
    ("novelty index", "4/820 = 0.0049"),
    ("trigger note", "820, reached, not crossed"),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(f"{'ok  ' if ok else 'MISS'} {name}")
    if not ok:
        bad += 1
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
