#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 063 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v77 (after Paper 063, 2026-11-25)"),
    ("E2 narrative append", "The contrast line's founding shape in its second filing: two models, an expert and an amateur"),
    ("E3 source index", "Paper 063 — O'Brien & Lewis, 'Contrastive Decoding Improves Reasoning in Large Language Models', arXiv:2309.09117v2 — Chapter 81."),
    ("E4 ledger", "Paper 063 (O'Brien & Lewis, contrastive decoding for reasoning) entered nine concepts"),
    ("E5 concept map count", "CLUSTERS (816 canonical concepts after Paper 063)"),
    ("E6 AT extension", "Paper 063 extends the cluster (Chapter 81): 1.2.808 contrastive decoding for reasoning"),
    ("E6b line's law in map", "weighs cluster J at 81.2.2 — not joined, the ranking mode its nearest approach since the crossing — and states the line's law at 1.2.811"),
    ("E8 machines", "Paper 063's machines (Chapter 81): the contrastive decoding machine"),
    ("E9 tally", "After Paper 063: 247 state machines are held (210 stated, 37 inferred)."),
    ("E10 reference append", "O'Brien & Lewis, 'Contrastive Decoding Improves Reasoning in Large Language Models', arXiv:2309.09117v2 — Chapter 81."),
    ("E11 standoff count", "and so on to 81.3.1 — 80 of them"),
    ("E12 path", "Paper 063 — Contrastive Decoding Improves Reasoning in Large Language Models (O'Brien & Lewis), filed as Chapter 81: cluster AT extended to seventeen papers"),
    ("E13 researchers", "PAPER 063 — Sean O'Brien, Mike Lewis (two authors; O'Brien new to the book, Lewis returning)"),
    ("E13b Lewis updated", "Mike Lewis stands at 1.5.6, updated, not redrawn: this is his second filing (Paper 061 before it)"),
    ("E14 count line", "THE COUNT: 323 named researchers and six companies — 284 across the 63 papers"),
    ("E15a checks count", "71 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060, 061, 062 and 063, Studies"),
    ("E16 detection", "Paper 063 (O'Brien & Lewis, contrastive decoding for reasoning): no evidence found of use without naming"),
    ("E18 drawing", "Paper 063 — the weaker voice, kept."),
    ("chapter heading", "# Chapter 81 — Paper 063: Contrastive Decoding Improves Reasoning in Large Language Models (O'Brien & Lewis)"),
    ("ch81 81.1.2", "# 81.1.2 — State machines"),
    ("ch81 81.1.3", "# 81.1.3 — The house check"),
    ("ch81 81.1.4", "# 81.1.4 — Caveats"),
    ("ch81 81.1.5", "# 81.1.5 — Open questions, novelty"),
    ("ch81 81.1.6", "# 81.1.6 — Author check #71"),
    ("ch81 81.2.1", "# 81.2.1 — Synthesis: the gap is the device"),
    ("ch81 81.2.2", "# 81.2.2 — Cluster placement"),
    ("ch81 81.3.1", "# 81.3.1 — References"),
    ("c808", "# 1.2.808 — contrastive decoding for reasoning"),
    ("c809", "# 1.2.809 — the logit-space reformulation"),
    ("c810", "# 1.2.810 — the ratio form"),
    ("c811", "# 1.2.811 — the expert–amateur gap"),
    ("c812", "# 1.2.812 — the partially-trained amateur"),
    ("c813", "# 1.2.813 — the amateur as a prompt state"),
    ("c814", "# 1.2.814 — contrastive ranking"),
    ("c815", "# 1.2.815 — the error trade"),
    ("c816", "# 1.2.816 — the copying reduction"),
    ("house check count", "forty-seven declarations, forty-seven pass"),
    ("parser finding", "the harness's arith parser is positional"),
    ("Q287", "Q287, THE GAP QUESTION"),
    ("Q288", "Q288, THE RANKING QUESTION"),
    ("Q289", "Q289, THE TRADE QUESTION"),
    ("Q290", "Q290, THE UNPUBLISHED AMATEUR QUESTION"),
    ("J holding", "1.2.716 remains J's only resident"),
    ("novelty index", "9/816 = 0.0110"),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(f"{'ok  ' if ok else 'MISS'} {name}")
    if not ok:
        bad += 1
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
