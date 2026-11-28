#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 059 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v73 (after Paper 059, 2026-11-25)"),
    ("E2 narrative append", "the difference between the two denoised results points away from them"),
    ("E3 source index", "Paper 059 — Karras et al., 'Guiding a Diffusion Model with a Bad Version of Itself', arXiv:2406.02507v3 — Chapter 77."),
    ("E4 ledger", "Paper 059 (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine, autoguidance) entered eight concepts"),
    ("E5 concept map count", "CLUSTERS (783 canonical concepts after Paper 059)"),
    ("E6 AV extension", "Standoff map for the extension of cluster AV — THE DENOISING TRAJECTORY: REASONING AS GENERATION IN A LEARNED LATENT SPACE (Paper 059, Chapter 77; its second paper)"),
    ("E7 foundations door", "Paper 059 adds no foundation: the trajectory it steers already stands on the country's ground"),
    ("E8 machines", "Paper 059's machines (Chapter 77): the guided sampling machine [stated]"),
    ("E9 tally", "After Paper 059: 238 state machines are held (201 stated, 37 inferred)."),
    ("E10 reference append", "Karras et al., 'Guiding a Diffusion Model with a Bad Version of Itself', arXiv:2406.02507v3 — Chapter 77."),
    ("E11 standoff count", "and so on to 77.3.1 — 76 of them"),
    ("E12 path", "Paper 059 — Guiding a Diffusion Model with a Bad Version of Itself (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine), filed as Chapter 77: cluster AV extended to two papers"),
    ("E13 researchers", "PAPER 059 — Tero Karras, Miika Aittala, Tuomas Kynkäänniemi, Jaakko Lehtinen, Timo Aila, Samuli Laine (six authors, all new to the book)"),
    ("E14 count line", "THE COUNT: 307 named researchers and six companies — 268 across the 59 papers"),
    ("E15a checks count", "67 checks stand run"),
    ("E15b checks list", "056, 057, 058 and 059, Studies"),
    ("E16 detection", "Paper 059 (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine, autoguidance): no evidence found"),
    ("E17 pass 36 log", "- Pass #36 (2026-11-25; Paper 059 filing; concept-count trigger — 783 canonical concepts crosses the 780 line set at Pass #35)"),
    ("E18 drawing", "Paper 059 — the twin lanterns, drawn."),
    ("chapter heading", "# Chapter 77 — Paper 059: Autoguidance (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine)"),
    ("ch77 77.1.2", "# 77.1.2 — State machines"),
    ("ch77 77.1.3", "# 77.1.3 — The house check"),
    ("ch77 77.1.4", "# 77.1.4 — Caveats"),
    ("ch77 77.1.5", "# 77.1.5 — Open questions, novelty"),
    ("ch77 77.1.6", "# 77.1.6 — Author check #67"),
    ("ch77 77.2.1", "# 77.2.1 — Synthesis: the contrast family, whole"),
    ("ch77 77.2.2", "# 77.2.2 — Cluster placement"),
    ("ch77 77.3.1", "# 77.3.1 — References"),
    ("c776", "# 1.2.776 — autoguidance"),
    ("c777", "# 1.2.777 — the bad version of itself"),
    ("c778", "# 1.2.778 — the shared-error difference"),
    ("c779", "# 1.2.779 — compatible degradations"),
    ("c780", "# 1.2.780 — the quality gap inside CFG"),
    ("c781", "# 1.2.781 — disentangled guidance"),
    ("c782", "# 1.2.782 — guidance at every noise level"),
    ("c783", "# 1.2.783 — the post-hoc EMA pair"),
    ("house check count", "twenty-seven declarations, twenty-seven exact"),
    ("Q271", "Q271, THE VERDICT QUESTION"),
    ("Q274", "Q274, THE SNAPSHOT QUESTION"),
    ("J holding", "a verdict measures it, and the measurement is spent as a value"),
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
