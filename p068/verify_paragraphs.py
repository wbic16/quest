#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 068 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p068/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v82 (after Paper 068, 2026-11-25)"),
    ("E2 narrative append", "The founding text of the book's most-descended device, filed after its descendants"),
    ("E3 source index", "Paper 068 — Jonathan Ho & Tim Salimans, 'Classifier-Free Diffusion Guidance', arXiv:2207.12598v1 — Chapter 86."),
    ("E4 ledger", "Paper 068 (Ho & Salimans, Classifier-Free Diffusion Guidance) entered five concepts"),
    ("E4b ledger no-restructure", "the count stands at 848 canonical concepts, and the next trigger stands at Paper 075 or 860 concepts"),
    ("E5 concept map count", "CLUSTERS (848 canonical concepts after Paper 068)"),
    ("E6 AV extension", "Standoff map for the extension of cluster AV — THE DENOISING TRAJECTORY: REASONING AS GENERATION IN A LEARNED LATENT SPACE (Paper 068, Chapter 86; its third paper)"),
    ("E6b AV standoff score", "the cluster stands on 1.3.372 (flow matching) and now on 1.3.380 (the score)"),
    ("E7 foundations door", "Added with Paper 068 (2026-11-25): foundation 1.3.380 — the score."),
    ("E8 machines", "Paper 068's machines (Chapter 86): the joint training machine"),
    ("E9 tally", "After Paper 068: 261 state machines are held (224 stated, 37 inferred)."),
    ("E10 reference append", "Ho & Salimans, 'Classifier-Free Diffusion Guidance', arXiv:2207.12598v1 — Chapter 86."),
    ("E11 standoff count", "and so on to 86.3.1 — 85 of them"),
    ("E12 path", "Paper 068 — Classifier-Free Diffusion Guidance (Ho & Salimans), filed as Chapter 86: cluster AV extended to three papers"),
    ("E12b path NEXT", "the next restructuring pass falls due at Paper 075 or 860 canonical concepts; questions stand open at Q310."),
    ("E13 researchers", "PAPER 068 — Jonathan Ho, Tim Salimans (two authors; both new to the book)"),
    ("E14 count line", "THE COUNT: 367 named researchers and six companies — 328 across the 68 papers"),
    ("E15a checks count", "76 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060, 061, 062, 063, 064, 065, 066, 067 and 068, Studies"),
    ("E16 detection", "Paper 068 (Ho & Salimans, Classifier-Free Diffusion Guidance): no evidence found of use without naming"),
    ("E18 drawing", "Paper 068 — the figure in the fog."),
    ("R800 revision device", "One network is trained to be two models — with the conditioning c, and with the null token ∅ in its place"),
    ("R800 shifted zero", "in the founding paper the name is w, counted from plain sampling at zero; in the language-model port the name is γ, counted from one — γ = 1 + w"),
    ("R800 source", "Source: Paper 068 (the founding text); the port as Paper 062 states it."),
    ("R801 revision limit", "what is present is the identity, exact in the limit the estimates approach and do not reach"),
    ("R801 source", "Source: Paper 068 (the founding text); the identity as Paper 062 states it."),
    ("c844", "# 1.2.844 — conditioning dropout"),
    ("c845", "# 1.2.845 — the missing potential"),
    ("c846", "# 1.2.846 — the negative term"),
    ("c847", "# 1.2.847 — the guidance tradeoff"),
    ("c848", "# 1.2.848 — the small slice"),
    ("f380", "# 1.3.380 — the score"),
    ("chapter heading", "# Chapter 86 — Paper 068: Classifier-Free Diffusion Guidance (Ho & Salimans)"),
    ("ch86 86.1.2", "# 86.1.2 — State machines"),
    ("ch86 86.1.3", "# 86.1.3 — The house check"),
    ("ch86 86.1.4", "# 86.1.4 — Caveats"),
    ("ch86 86.1.5", "# 86.1.5 — Open questions, novelty"),
    ("ch86 86.1.6", "# 86.1.6 — Author check #76"),
    ("ch86 86.2.1", "# 86.2.1 — Synthesis: the root corrects the portrait"),
    ("ch86 86.2.2", "# 86.2.2 — Cluster placement"),
    ("ch86 86.3.1", "# 86.3.1 — References"),
    ("Q307", "Q307, THE MISSING POTENTIAL QUESTION."),
    ("Q310", "Q310, THE STEP-COUNT QUESTION."),
    ("novelty Ho", "NOVELTY BY AUTHOR — Jonathan Ho: True +1 (the house check, 86.1.3), False +0, Unknown +9"),
]

bad = 0
for name, marker in MARKERS:
    m = re.sub(r"\s+", " ", marker)
    ok = m in flat
    if not ok:
        bad += 1
    print(f"{'ok  ' if ok else 'MISS'} {name}")
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
