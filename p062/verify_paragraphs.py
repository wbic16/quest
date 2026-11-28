#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 062 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v76 (after Paper 062, 2026-11-25)"),
    ("E2 narrative append", "one model under two conditionings, the prompt against its own absence"),
    ("E3 source index", "Paper 062 — Sanchez et al., 'Stay on Topic with Classifier-Free Guidance', arXiv:2306.17806v1 — Chapter 80."),
    ("E4 ledger", "Paper 062 (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman, classifier-free guidance) entered eight concepts"),
    ("E5 concept map count", "CLUSTERS (807 canonical concepts after Paper 062)"),
    ("E6 AT extension", "Paper 062 extends the cluster (Chapter 80): 1.2.800 classifier-free guidance"),
    ("E6b contrast root in map", "the shape the line's other members descend from, filed after them"),
    ("E7 foundations door", "Added with Paper 062 (2026-11-25): foundation 1.3.378 — Bayes' rule."),
    ("E8 machines", "Paper 062's machines (Chapter 80): the classifier-free guidance decoding machine"),
    ("E9 tally", "After Paper 062: 244 state machines are held (207 stated, 37 inferred)."),
    ("E10 reference append", "Sanchez et al., 'Stay on Topic with Classifier-Free Guidance', arXiv:2306.17806v1 — Chapter 80."),
    ("E11 standoff count", "and so on to 80.3.1 — 79 of them"),
    ("E12 path", "Paper 062 — Stay on Topic with Classifier-Free Guidance (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman), filed as Chapter 80: cluster AT extended to sixteen papers"),
    ("E13 researchers", "PAPER 062 — Guillaume Sanchez, Honglu Fan, Alexander Spangher, Elad Levi, Pawan Sasanka Ammanamanchi, Stella Biderman (six authors; all six new to the book"),
    ("E14 count line", "THE COUNT: 322 named researchers and six companies — 283 across the 62 papers"),
    ("E15a checks count", "70 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060, 061 and 062, Studies"),
    ("E16 detection", "Paper 062 (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman, classifier-free guidance): no evidence found of use without naming"),
    ("E18 drawing", "Paper 062 — the voice, doubled."),
    ("chapter heading", "# Chapter 80 — Paper 062: Stay on Topic with Classifier-Free Guidance (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman)"),
    ("ch80 80.1.2", "# 80.1.2 — State machines"),
    ("ch80 80.1.3", "# 80.1.3 — The house check"),
    ("ch80 80.1.4", "# 80.1.4 — Caveats"),
    ("ch80 80.1.5", "# 80.1.5 — Open questions, novelty"),
    ("ch80 80.1.6", "# 80.1.6 — Author check #70"),
    ("ch80 80.2.1", "# 80.2.1 — Synthesis: the ancestor, filed last"),
    ("ch80 80.2.2", "# 80.2.2 — Cluster placement"),
    ("ch80 80.3.1", "# 80.3.1 — References"),
    ("c800", "# 1.2.800 — classifier-free guidance"),
    ("c801", "# 1.2.801 — the implicit classifier"),
    ("c802", "# 1.2.802 — the negative prompt"),
    ("c803", "# 1.2.803 — the dropped prefix"),
    ("c804", "# 1.2.804 — the doubling exchange"),
    ("c805", "# 1.2.805 — the validity–quality split"),
    ("c806", "# 1.2.806 — the zeroed tail"),
    ("c807", "# 1.2.807 — entropy without instruction"),
    ("f378", "# 1.3.378 — Bayes' rule"),
    ("house check count", "eighteen declarations, eighteen pass"),
    ("Q283", "Q283, THE STUB QUESTION"),
    ("Q286", "Q286, THE AMPLIFIED-INSTRUCTION QUESTION"),
    ("J holding", "1.2.716 remains J's only resident"),
    ("AV kinship", "AV KINSHIP, WEIGHED AND RECORDED AS KINSHIP."),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(f"{'ok  ' if ok else 'MISS'} {name}")
    if not ok:
        bad += 1
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
