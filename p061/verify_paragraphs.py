#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 061 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v75 (after Paper 061, 2026-11-25)"),
    ("E2 narrative append", "one model run with its evidence and without it, the difference amplified"),
    ("E3 source index", "Paper 061 — Shi et al., 'Trusting Your Evidence: Hallucinate Less with Context-aware Decoding', arXiv:2305.14739v1 — Chapter 79."),
    ("E4 ledger", "Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, context-aware decoding) entered nine concepts"),
    ("E5 concept map count", "CLUSTERS (799 canonical concepts after Paper 061)"),
    ("E6 AT extension", "Paper 061 extends the cluster (Chapter 79): 1.2.791 context-aware decoding"),
    ("E6b contrast line named in map", "the cluster's contrast members are named a sub-country, the contrast line (79.2.2)"),
    ("E7 foundations door", "Added with Paper 061 (2026-11-25): foundation 1.3.377 — pointwise mutual information."),
    ("E8 machines", "Paper 061's machines (Chapter 79): the context-aware decoding machine"),
    ("E9 tally", "After Paper 061: 242 state machines are held (205 stated, 37 inferred)."),
    ("E10 reference append", "Shi et al., 'Trusting Your Evidence: Hallucinate Less with Context-aware Decoding', arXiv:2305.14739v1 — Chapter 79."),
    ("E11 standoff count", "and so on to 79.3.1 — 78 of them"),
    ("E12 path", "Paper 061 — Trusting Your Evidence: Hallucinate Less with Context-aware Decoding (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih), filed as Chapter 79: cluster AT extended to fifteen papers"),
    ("E13 researchers", "PAPER 061 — Weijia Shi, Xiaochuang Han, Mike Lewis, Yulia Tsvetkov, Luke Zettlemoyer, Scott Wen-tau Yih (six authors; all six new to the book"),
    ("E14 count line", "THE COUNT: 316 named researchers and six companies — 277 across the 61 papers"),
    ("E15a checks count", "69 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060 and 061, Studies"),
    ("E16 detection", "Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, context-aware decoding): no evidence found of use without naming"),
    ("E18 drawing", "Paper 061 — the witness, weighed."),
    ("chapter heading", "# Chapter 79 — Paper 061: Trusting Your Evidence (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih)"),
    ("ch79 79.1.2", "# 79.1.2 — State machines"),
    ("ch79 79.1.3", "# 79.1.3 — The house check"),
    ("ch79 79.1.4", "# 79.1.4 — Caveats"),
    ("ch79 79.1.5", "# 79.1.5 — Open questions, novelty"),
    ("ch79 79.1.6", "# 79.1.6 — Author check #69"),
    ("ch79 79.2.1", "# 79.2.1 — Synthesis: the reference, withheld"),
    ("ch79 79.2.2", "# 79.2.2 — Cluster placement"),
    ("ch79 79.3.1", "# 79.3.1 — References"),
    ("c791", "# 1.2.791 — context-aware decoding"),
    ("c792", "# 1.2.792 — the context-free prior"),
    ("c793", "# 1.2.793 — the context–token PMI"),
    ("c794", "# 1.2.794 — the adjustment level"),
    ("c795", "# 1.2.795 — the independence cancellation"),
    ("c796", "# 1.2.796 — the knowledge conflict"),
    ("c797", "# 1.2.797 — the entity-swap test"),
    ("c798", "# 1.2.798 — the memorization trap"),
    ("c799", "# 1.2.799 — the trusted-context presumption"),
    ("f377", "# 1.3.377 — pointwise mutual information"),
    ("house check count", "fourteen declarations, fourteen exact"),
    ("Q279", "Q279, THE TRUST QUESTION"),
    ("Q282", "Q282, THE GROWTH QUESTION"),
    ("J holding", "Steering moves the judged object; a verdict measures it"),
    ("contrast line naming", "THE CONTRAST LINE, NAMED."),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(f"{'ok  ' if ok else 'MISS'} {name}")
    if not ok:
        bad += 1
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
