#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 065 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v79 (after Paper 065, 2026-11-25)"),
    ("E2 narrative append", "The instrument the book is measured with, filed in itself"),
    ("E3 source index", "Paper 065 — Gao et al., 'A framework for few-shot language model evaluation', Zenodo deposit v0.4.0 (DOI 10.5281/zenodo.10256836) — Chapter 83."),
    ("E4 ledger", "Paper 065 (Gao et al., the evaluation harness) entered seven concepts"),
    ("E4b ledger restructure", "Restructuring Pass #38 ran with the filing (the 820-concept trigger reached at Paper 064)"),
    ("E5 concept map count", "CLUSTERS (827 canonical concepts after Paper 065)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE ANSWER KEY: THE MEASURE AS A FIXED TABLE (Paper 065, Chapter 83; its fourth paper)"),
    ("E6b AY standoff J", "1.2.716 remains its only resident (83.2.2)"),
    ("E8 machines", "Paper 065's machines (Chapter 83): the evaluation machine"),
    ("E9 tally", "After Paper 065: 253 state machines are held (216 stated, 37 inferred)."),
    ("E10 reference append", "Gao, Tow, Abbasi, Biderman, Black, DiPofi, Foster, Golding, Hsu, Le Noac'h, Li, McDonell, Muennighoff, Ociepa, Phang, Reynolds, Schoelkopf, Skowron, Sutawika, Tang, Thite, Wang, Wang & Zou, 'A framework for few-shot language model evaluation', Zenodo deposit v0.4.0 (DOI 10.5281/zenodo.10256836) — Chapter 83."),
    ("E11 standoff count", "and so on to 83.3.1 — 82 of them"),
    ("E12 path", "Paper 065 — A Framework for Few-Shot Language Model Evaluation (Gao, Tow, Abbasi, Biderman, Black, DiPofi, Foster, Golding, Hsu, Le Noac'h, Li, McDonell, Muennighoff, Ociepa, Phang, Reynolds, Schoelkopf, Skowron, Sutawika, Tang, Thite, Wang, Wang & Zou), filed as Chapter 83: cluster AY extended to four papers"),
    ("E12b path NEXT", "the lines set by Pass #38, run with this filing; questions stand open at Q298."),
    ("E13 researchers", "PAPER 065 — Leo Gao, Jonathan Tow, Baber Abbasi, Stella Biderman, Sid Black, Anthony DiPofi, Charles Foster, Laurence Golding, Jeffrey Hsu, Alain Le Noac'h, Haonan Li, Kyle McDonell, Niklas Muennighoff, Chris Ociepa, Jason Phang, Laria Reynolds, Hailey Schoelkopf, Aviya Skowron, Lintang Sutawika, Eric Tang, Anish Thite, Ben Wang, Kevin Wang, Andy Zou (twenty-four authors; twenty-three new to the book, one returning)"),
    ("E14 count line", "THE COUNT: 355 named researchers and six companies — 316 across the 65 papers"),
    ("E15a checks count", "73 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060, 061, 062, 063, 064 and 065, Studies"),
    ("E16 detection", "Paper 065 (Gao, Tow, Abbasi, Biderman, Black, DiPofi, Foster, Golding, Hsu, Le Noac'h, Li, McDonell, Muennighoff, Ociepa, Phang, Reynolds, Schoelkopf, Skowron, Sutawika, Tang, Thite, Wang, Wang & Zou, the evaluation harness): no evidence found of use without naming"),
    ("E18 drawing", "Paper 065 — the examination hall."),
    ("chapter heading", "# Chapter 83 — Paper 065: A Framework for Few-Shot Language Model Evaluation (Gao et al.)"),
    ("ch83 83.1.2", "# 83.1.2 — State machines"),
    ("ch83 83.1.3", "# 83.1.3 — The house check"),
    ("ch83 83.1.4", "# 83.1.4 — Caveats"),
    ("ch83 83.1.5", "# 83.1.5 — Open questions, novelty"),
    ("ch83 83.1.6", "# 83.1.6 — Author check #73"),
    ("ch83 83.2.1", "# 83.2.1 — Synthesis: the instrument steps into the book"),
    ("ch83 83.2.2", "# 83.2.2 — Cluster placement"),
    ("ch83 83.3.1", "# 83.3.1 — References"),
    ("c821", "# 1.2.821 — the evaluation harness"),
    ("c822", "# 1.2.822 — the task as configuration"),
    ("c823", "# 1.2.823 — the three requests"),
    ("c824", "# 1.2.824 — the length-normalized choice"),
    ("c825", "# 1.2.825 — the seeded few-shot draw"),
    ("c826", "# 1.2.826 — the decontamination pass"),
    ("c827", "# 1.2.827 — the bootstrap error bar"),
    ("house check count", "twenty-nine declarations, twenty-nine pass"),
    ("Q295", "Q295, THE CITATION QUESTION"),
    ("Q296", "Q296, THE NORMALIZATION QUESTION"),
    ("Q297", "Q297, THE CONTAMINATION QUESTION"),
    ("Q298", "Q298, THE VERSION QUESTION"),
    ("J holding line", "1.2.716 remains J's only resident"),
    ("novelty index", "NOVELTY INDEX. 7/827 = 0.0085"),
    ("trigger note", "The next trigger stands at Paper 070 or 840 canonical concepts."),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(("ok      " if ok else "MISSING ") + name)
    if not ok:
        bad += 1
print(f"{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
