#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 069 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p069/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v83 (after Paper 069, 2026-11-25)"),
    ("E2 narrative append", "The trajectory country widens its cargo and gains a memory"),
    ("E3 source index", "Paper 069 — Ting Chen, Ruixiang Zhang & Geoffrey Hinton, 'Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning', arXiv:2208.04202v2 — Chapter 87."),
    ("E4 ledger", "Paper 069 (Chen, Zhang & Hinton, Analog Bits) entered five concepts"),
    ("E4b ledger no-restructure", "the count stands at 853 canonical concepts, and the next trigger stands at Paper 075 or 860 concepts"),
    ("E5 concept map count", "CLUSTERS (853 canonical concepts after Paper 069)"),
    ("E6 AV extension", "Standoff map for the extension of cluster AV — THE DENOISING TRAJECTORY: REASONING AS GENERATION IN A LEARNED LATENT SPACE (Paper 069, Chapter 87; its fourth paper)"),
    ("E6b AV standoff bit", "1.3.380 (the score) and now 1.3.381 (the bit)"),
    ("E7 foundations door", "Added with Paper 069 (2026-11-25): foundation 1.3.381 — the bit."),
    ("E8 machines", "Paper 069's machines (Chapter 87): the Bit Diffusion training machine"),
    ("E9 tally", "After Paper 069: 263 state machines are held (226 stated, 37 inferred)."),
    ("E10 reference append", "Chen, Zhang & Hinton, 'Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning', arXiv:2208.04202v2 — Chapter 87."),
    ("E11 standoff count", "and so on to 87.3.1 — 86 of them"),
    ("E12 path", "Paper 069 — Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning (Chen, Zhang & Hinton), filed as Chapter 87: cluster AV extended to four papers"),
    ("E12b path NEXT", "the next restructuring pass falls due at Paper 075 or 860 canonical concepts; questions stand open at Q314."),
    ("E13 researchers", "PAPER 069 — Ting Chen, Ruixiang Zhang, Geoffrey Hinton (three authors; Chen and Hinton new to the book, Zhang returning)"),
    ("E13b Zhang line", "NOVELTY SCORE (first drawing 2026-11-24; last updated 2026-11-25): True 2, False 0, Unknown 27, Fiction 0."),
    ("E13c Zhang increments", "Paper 069 adds its own increments, carried whole: True +1 — the verified internal arithmetic (87.1.3); Unknown +9"),
    ("E14 count line", "THE COUNT: 369 named researchers and six companies — 330 across the 69 papers"),
    ("E15a checks count", "77 checks stand run"),
    ("E15b checks list", "067, 068 and 069, Studies"),
    ("E16 detection", "Paper 069 (Chen, Zhang & Hinton, Analog Bits): no evidence found of use without naming"),
    ("E18 drawing", "Paper 069 — the soft coins."),
    ("c849", "# 1.2.849 — analog bits"),
    ("c850", "# 1.2.850 — self-conditioning"),
    ("c851", "# 1.2.851 — asymmetric time intervals"),
    ("c852", "# 1.2.852 — self-guidance"),
    ("c853", "# 1.2.853 — the priced order"),
    ("f381", "# 1.3.381 — the bit"),
    ("chapter heading", "# Chapter 87 — Paper 069: Analog Bits (Chen, Zhang & Hinton)"),
    ("ch87 87.1.2", "# 87.1.2 — State machines"),
    ("ch87 87.1.3", "# 87.1.3 — The house check"),
    ("ch87 87.1.4", "# 87.1.4 — Caveats"),
    ("ch87 87.1.5", "# 87.1.5 — Open questions, novelty"),
    ("ch87 87.1.6", "# 87.1.6 — Author check #77"),
    ("ch87 87.2.1", "# 87.2.1 — Synthesis: the trajectory learns new cargo"),
    ("ch87 87.2.2", "# 87.2.2 — Cluster placement"),
    ("ch87 87.3.1", "# 87.3.1 — References"),
    ("Q311", "Q311, THE CONCENTRATION QUESTION."),
    ("Q314", "Q314, THE TRANSFER QUESTION."),
    ("novelty Chen", "NOVELTY BY AUTHOR — Ting Chen: True +1 (the house check, 87.1.3), False +0, Unknown +9"),
    ("novelty Hinton", "NOVELTY BY AUTHOR — Geoffrey Hinton: True +1, False +0, Unknown +9, Fiction +0."),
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
