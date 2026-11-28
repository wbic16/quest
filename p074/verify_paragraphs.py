#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 074 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p074/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v88 (after Paper 074, 2026-11-25)"),
    ("E2 narrative append", "The examination country gains its smallest table"),
    ("E3 source index", "Paper 074 — Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1 — Chapter 92."),
    ("E4 ledger", "Paper 074 (Bisk et al., PIQA: Reasoning about Physical Commonsense in Natural Language) entered seven concepts"),
    ("E4b ledger no-restructure", "No restructuring falls due: the count stands at 888 canonical concepts, and Pass #41 set the next trigger at Paper 085 or 900 concepts."),
    ("E5 concept map count", "CLUSTERS (888 canonical concepts after Paper 074)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE PAIRED EXAMINATION: THE PHYSICAL WORLD IN TWO SOLUTIONS (Paper 074, Chapter 92; its tenth paper)"),
    ("E6b AY standoff tail", "they reach back to Chapter 56, whose bibliography queued the paper."),
    ("E8 machines", "Paper 074's machines (Chapter 92): the pair-scoring machine"),
    ("E9 tally", "After Paper 074: 278 state machines are held (241 stated, 37 inferred)."),
    ("E10 reference append", "Bisk, Zellers, Le Bras, Gao & Choi, 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1 — Chapter 92."),
    ("E11 standoff count", "and so on to 92.3.1 — 91 of them"),
    ("E12 path", "Paper 074 — PIQA: Reasoning about Physical Commonsense in Natural Language (Bisk et al.), filed as Chapter 92: cluster AY extended to ten papers"),
    ("E12b path NEXT", "NEXT: the next restructuring pass falls due at Paper 085 or 900 canonical concepts; questions stand open at Q334."),
    ("E13 researchers", "PAPER 074 — Yonatan Bisk, Rowan Zellers, Ronan Le Bras, Jianfeng Gao, Yejin Choi"),
    ("E13c researchers tail", "The author check (#82, 92.1.6) finds no evidence of use without naming for any of the five."),
    ("E14 count line", "THE COUNT: 453 named researchers and six companies — 423 across the 74 papers"),
    ("E15a checks count", "82 checks stand run"),
    ("E15b checks list", "067, 068, 069, 070, 071, 072, 073 and 074, Studies"),
    ("E16 detection", "Paper 074 (Bisk et al., PIQA: Reasoning about Physical Commonsense in Natural Language): no evidence found of use without naming"),
    ("E18 drawing", "Paper 074 — the examiner of small things."),
    ("c882", "# 1.2.882 — the paired examination"),
    ("c883", "# 1.2.883 — the trick solution"),
    ("c884", "# 1.2.884 — the adversarial filter"),
    ("c885", "# 1.2.885 — reporting bias"),
    ("c886", "# 1.2.886 — the matched surface"),
    ("c887", "# 1.2.887 — the pivot word"),
    ("c888", "# 1.2.888 — the convenience choice"),
    ("chapter heading", "# Chapter 92 — Paper 074: PIQA: Reasoning about Physical Commonsense in Natural Language (Bisk et al.)"),
    ("ch92 92.1.2", "# 92.1.2 — State machines"),
    ("ch92 92.1.3", "# 92.1.3 — The house check"),
    ("ch92 92.1.4", "# 92.1.4 — Caveats"),
    ("ch92 92.1.5", "# 92.1.5 — Open questions, novelty"),
    ("ch92 92.1.6", "# 92.1.6 — Author check #82"),
    ("ch92 92.2.1", "# 92.2.1 — Synthesis: the way that works, and the way that almost does"),
    ("ch92 92.2.2", "# 92.2.2 — Cluster placement"),
    ("ch92 92.3.1", "# 92.3.1 — References"),
    ("Q331", "Q331, THE TOKEN QUESTION."),
    ("Q334", "Q334, THE RELATIONS QUESTION."),
    ("J weighing", "1.2.716 remains cluster J's only resident"),
    ("novelty first", "NOVELTY BY AUTHOR — Yonatan Bisk: True +1 (the house check, 92.1.3), False +0, Unknown +11 (the seven concepts 1.2.882-1.2.888, and Q331-Q334), Fiction +0."),
    ("novelty tail", "All five authors are new to the book; their vectors are drawn fresh at 1.5.6 (92.1.6)."),
]

bad = 0
for name, marker in MARKERS:
    m = re.sub(r"\s+", " ", marker)
    ok = m in flat
    if not ok:
        bad += 1
    print(f"{'ok  ' if ok else 'MISS'} {name}")
print(f"\n{len(MARKERS) - bad}/{len(MARKERS)} markers present in {PHEXT}")
sys.exit(1 if bad else 0)
