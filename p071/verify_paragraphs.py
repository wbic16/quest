#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 071 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p071/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v85 (after Paper 071, 2026-11-25)"),
    ("E2 narrative append", "The examination country gains its second founding for code"),
    ("E3 source index", "Paper 071 — Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1 — Chapter 89."),
    ("E4 ledger", "Paper 071 (Austin et al., Program Synthesis with Large Language Models) entered seven concepts"),
    ("E4b ledger Sutton", "Charles Sutton returns, a co-author of Paper 017, his vector drawn from that entry's collective drawing carried forward."),
    ("E5 concept map count", "CLUSTERS (867 canonical concepts after Paper 071)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE COMMISSIONED TABLE: EXAMINATIONS BUILT TO ORDER (Paper 071, Chapter 89; its seventh paper)"),
    ("E6b AY standoff tail", "they reach back to Chapter 56, whose bibliography queued the paper, and to Chapter 88, its sibling filed one leg earlier."),
    ("E8 machines", "Paper 071's machines (Chapter 89): the sampling-and-filtering grading machine"),
    ("E9 tally", "After Paper 071: 269 state machines are held (232 stated, 37 inferred)."),
    ("E10 reference append", "Austin, Odena, Nye, Bosma, Michalewski, Dohan, Jiang, Cai, Terry, Le & Sutton, 'Program Synthesis with Large Language Models', arXiv:2108.07732v1 — Chapter 89."),
    ("E11 standoff count", "and so on to 89.3.1 — 88 of them"),
    ("E12 path", "Paper 071 — Program Synthesis with Large Language Models (Austin et al.), filed as Chapter 89: cluster AY extended to seven papers"),
    ("E12b path NEXT", "NEXT: the next restructuring pass falls due at Paper 080 or 880 canonical concepts; questions stand open at Q322."),
    ("E13 researchers", "PAPER 071 — Jacob Austin, Augustus Odena, Maxwell Nye, Maarten Bosma,"),
    ("E13b Sutton score line", "NOVELTY SCORE (first drawing 2026-11-14; last updated 2026-11-25): True 1, False 0, Unknown 32, Fiction 0"),
    ("E13c researchers tail", "The author check (#79, 89.1.6) finds no evidence of use without naming for any of the eleven."),
    ("E14 count line", "THE COUNT: 437 named researchers and six companies — 399 across the 71 papers"),
    ("E15a checks count", "79 checks stand run"),
    ("E15b checks list", "067, 068, 069, 070 and 071, Studies"),
    ("E16 detection", "Paper 071 (Austin et al., Program Synthesis with Large Language Models): no evidence found of use without naming"),
    ("E18 drawing", "Paper 071 — the examiner who commissioned the questions."),
    ("c861", "# 1.2.861 — the crowd-written examination"),
    ("c862", "# 1.2.862 — the translated examination"),
    ("c863", "# 1.2.863 — the assert diet"),
    ("c864", "# 1.2.864 — the challenge tests"),
    ("c865", "# 1.2.865 — the hard-coded pass"),
    ("c866", "# 1.2.866 — the one-sentence repair"),
    ("c867", "# 1.2.867 — the execution gap"),
    ("chapter heading", "# Chapter 89 — Paper 071: Program Synthesis with Large Language Models (Austin et al.)"),
    ("ch89 89.1.2", "# 89.1.2 — State machines"),
    ("ch89 89.1.3", "# 89.1.3 — The house check"),
    ("ch89 89.1.4", "# 89.1.4 — Caveats"),
    ("ch89 89.1.5", "# 89.1.5 — Open questions, novelty"),
    ("ch89 89.1.6", "# 89.1.6 — Author check #79"),
    ("ch89 89.2.1", "# 89.2.1 — Synthesis: the sibling filed second"),
    ("ch89 89.2.2", "# 89.2.2 — Cluster placement"),
    ("ch89 89.3.1", "# 89.3.1 — References"),
    ("Q319", "Q319, THE ASSERT-DIET QUESTION."),
    ("Q322", "Q322, THE CURATION QUESTION."),
    ("novelty first", "NOVELTY BY AUTHOR — Jacob Austin: True +1 (the house check, 89.1.3), False +0, Unknown +11 (the seven concepts 1.2.861-1.2.867, and Q319-Q322), Fiction +0."),
    ("novelty Sutton", "NOVELTY BY AUTHOR — Charles Sutton: True +1, False +0, Unknown +11, Fiction +0."),
    ("novelty tail", "Ten of the eleven authors are new to the book; Charles Sutton returns, a co-author of Paper 017 (Chapter 27), and his vector is drawn at 1.5.6 (89.1.6)."),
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
