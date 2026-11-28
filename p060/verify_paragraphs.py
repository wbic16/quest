#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 060 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v74 (after Paper 060, 2026-11-25)"),
    ("E2 narrative append", "one block, looped on its own output with the prompt re-injected at every step"),
    ("E3 source index", "Paper 060 — Yang et al., 'Looped Transformers are Better at Learning Learning Algorithms', arXiv:2311.12424v3 — Chapter 78."),
    ("E4 ledger", "Paper 060 (Yang, Lee, Nowak & Papailiopoulos, the learned learning algorithm) entered seven concepts"),
    ("E5 concept map count", "CLUSTERS (790 canonical concepts after Paper 060)"),
    ("E6 AT extension", "Paper 060 extends the cluster (Chapter 78): 1.2.784 the learned learning algorithm"),
    ("E7 foundations door", "Added with Paper 060 (2026-11-25): foundation 1.3.376 — fixed-point iteration."),
    ("E8 machines", "Paper 060's machines (Chapter 78): the looped in-context solver [stated]"),
    ("E9 tally", "After Paper 060: 240 state machines are held (203 stated, 37 inferred)."),
    ("E10 reference append", "Yang et al., 'Looped Transformers are Better at Learning Learning Algorithms', arXiv:2311.12424v3 — Chapter 78."),
    ("E11 standoff count", "and so on to 78.3.1 — 77 of them"),
    ("E12 path", "Paper 060 — Looped Transformers are Better at Learning Learning Algorithms (Yang, Lee, Nowak & Papailiopoulos), filed as Chapter 78: cluster AT extended to fourteen papers"),
    ("E13 researchers", "PAPER 060 — Liu Yang, Kangwook Lee, Robert Nowak, Dimitris Papailiopoulos (four authors; three new to the book"),
    ("E14 count line", "THE COUNT: 310 named researchers and six companies — 271 across the 60 papers"),
    ("E15a checks count", "68 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059 and 060, Studies"),
    ("E16 detection", "Paper 060 (Yang, Lee, Nowak & Papailiopoulos, the learned learning algorithm): no evidence found of use without naming"),
    ("E17 pass 37 log", "- Pass #37 (2026-11-25; Paper 060 filing; paper-count trigger — Paper 060 was itself the trigger set at Pass #36)"),
    ("E18 drawing", "Paper 060 — the one tool, drawn."),
    ("E19 revision 1.2.680", "Revision, 2026-11-25 (Paper 060): the device's source paper is now filed (Chapter 78)"),
    ("chapter heading", "# Chapter 78 — Paper 060: Learning Learning Algorithms (Yang, Lee, Nowak & Papailiopoulos)"),
    ("ch78 78.1.2", "# 78.1.2 — State machines"),
    ("ch78 78.1.3", "# 78.1.3 — The house check"),
    ("ch78 78.1.4", "# 78.1.4 — Caveats"),
    ("ch78 78.1.5", "# 78.1.5 — Open questions, novelty"),
    ("ch78 78.1.6", "# 78.1.6 — Author check #68"),
    ("ch78 78.2.1", "# 78.2.1 — Synthesis: the ancestor, read whole"),
    ("ch78 78.2.2", "# 78.2.2 — Cluster placement"),
    ("ch78 78.3.1", "# 78.3.1 — References"),
    ("c784", "# 1.2.784 — the learned learning algorithm"),
    ("c785", "# 1.2.785 — the truncated loss window"),
    ("c786", "# 1.2.786 — the fixed point past the training horizon"),
    ("c787", "# 1.2.787 — loop budget as a difficulty measure"),
    ("c788", "# 1.2.788 — the loop's simplicity bias"),
    ("c789", "# 1.2.789 — monotone refinement of the iterate"),
    ("c790", "# 1.2.790 — the iteration–layer exchange rate"),
    ("f376", "# 1.3.376 — fixed-point iteration"),
    ("house check count", "ten declarations, ten exact"),
    ("Q275", "Q275, THE ALGORITHM QUESTION"),
    ("Q278", "Q278, THE HORIZON QUESTION"),
    ("J holding", "The fixed point is a destination, not a verdict."),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(f"{'ok  ' if ok else 'MISS'} {name}")
    if not ok:
        bad += 1
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
