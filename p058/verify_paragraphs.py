#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 058 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v72 (after Paper 058, 2026-11-25)"),
    ("E2 narrative append", "its key zero-padded to the contract's width"),
    ("E3 source index", "Paper 058 — HuggingFaceH4, 'AIME 2024', huggingface.co/datasets/ HuggingFaceH4/aime_2024 — Chapter 76."),
    ("E4 ledger", "Paper 058 (HuggingFaceH4, AIME 2024) entered seven concepts"),
    ("E5 concept map count", "CLUSTERS (775 canonical concepts after Paper 058)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE ANSWER KEY: THE MEASURE AS A FIXED TABLE (Paper 058, Chapter 76; its third paper)"),
    ("E7 foundations door", "Paper 058 adds no foundation: the integer answer contract (1.2.698) and the exact-match verdict (1.2.700) its key obeys"),
    ("E8 machines", "Paper 058's machines (Chapter 76): the scoring machine [inferred]"),
    ("E9 tally", "After Paper 058: 236 state machines are held (199 stated, 37 inferred)."),
    ("E10 reference append", "HuggingFaceH4, 'AIME 2024', huggingface.co/datasets/ HuggingFaceH4/aime_2024 — Chapter 76."),
    ("E11 standoff count", "and so on to 76.3.1 — 75 of them"),
    ("E12 path", "Paper 058 — AIME 2024 (HuggingFaceH4), filed as Chapter 76: cluster AY extended to three papers"),
    ("E13 researchers", "PAPER 058 — HuggingFaceH4 (Hugging Face's in-house research team; entered as a company, the sixth in the book"),
    ("E14 count line", "THE COUNT: 301 named researchers and six companies — 262 across the 58 papers"),
    ("E15a checks count", "66 checks stand run"),
    ("E15b checks list", "055, 056, 057 and 058, Studies"),
    ("E16 detection", "Paper 058 (HuggingFaceH4, AIME 2024): no evidence found"),
    ("E18 drawing", "Paper 058 — the earlier examination, drawn."),
    ("chapter heading", "# Chapter 76 — Paper 058: AIME 2024 (HuggingFaceH4)"),
    ("ch76 76.1.2", "# 76.1.2 — State machines"),
    ("ch76 76.1.3", "# 76.1.3 — The house check"),
    ("ch76 76.1.4", "# 76.1.4 — Caveats"),
    ("ch76 76.1.5", "# 76.1.5 — Open questions, novelty"),
    ("ch76 76.1.6", "# 76.1.6 — Author check #66"),
    ("ch76 76.2.1", "# 76.2.1 — Synthesis: the pair on the table"),
    ("ch76 76.2.2", "# 76.2.2 — Cluster placement"),
    ("ch76 76.3.1", "# 76.3.1 — References"),
    ("c769", "# 1.2.769 — the derived benchmark"),
    ("c770", "# 1.2.770 — the solution-carrying row"),
    ("c771", "# 1.2.771 — the row's provenance"),
    ("c772", "# 1.2.772 — the zero-padded key"),
    ("c773", "# 1.2.773 — the year pair"),
    ("c774", "# 1.2.774 — the validation set"),
    ("c775", "# 1.2.775 — the one-file sittings"),
    ("house check count", "fifty-six checks, fifty-six exact, no failures"),
    ("Q267", "Q267, THE PADDING QUESTION"),
    ("Q270", "Q270, THE VALIDATION QUESTION"),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(f"{'ok  ' if ok else 'MISS'} {name}")
    if not ok:
        bad += 1
        print(f"     marker: {marker[:100]}")
print(f"{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
