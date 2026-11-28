#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 073 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p073/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v87 (after Paper 073, 2026-11-25)"),
    ("E2 narrative append", "The examination country gains its broadest table"),
    ("E3 source index", "Paper 073 — Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3 — Chapter 91."),
    ("E4 ledger", "Paper 073 (Hendrycks et al., Measuring Massive Multitask Language Understanding) entered seven concepts"),
    ("E4b ledger restructuring", "A restructuring falls due: the count stands at 881 canonical concepts, across the 880 line Pass #40 set; the pass stands for its own brief."),
    ("E5 concept map count", "CLUSTERS (881 canonical concepts after Paper 073)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE BREADTH EXAMINATION: THE WHOLE CURRICULUM IN ONE TABLE (Paper 073, Chapter 91; its ninth paper)"),
    ("E6b AY standoff tail", "they reach back to Chapter 56, whose bibliography queued the paper, and to Chapter 83, which filed one of its authors first."),
    ("E8 machines", "Paper 073's machines (Chapter 91): the prompted-examination machine"),
    ("E9 tally", "After Paper 073: 275 state machines are held (238 stated, 37 inferred)."),
    ("E10 reference append", "Hendrycks, Burns, Basart, Zou, Mazeika, Song & Steinhardt, 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3 — Chapter 91."),
    ("E11 standoff count", "and so on to 91.3.1 — 90 of them"),
    ("E12 path", "Paper 073 — Measuring Massive Multitask Language Understanding (Hendrycks et al.), filed as Chapter 91: cluster AY extended to nine papers"),
    ("E12b path NEXT", "NEXT: a restructuring pass falls due — the count stands at 881 canonical concepts, across the 880 line Pass #40 set — and stands for its own briefed pass; the next paper trigger stands at Paper 080; questions stand open at Q330."),
    ("E13 researchers", "PAPER 073 — Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, Jacob Steinhardt"),
    ("E13b Zou score line", "NOVELTY SCORE (first drawing 2026-11-14; last updated 2026-11-25): True 1, False 0, Unknown 22, Fiction 0"),
    ("E13c researchers tail", "The author check (#81, 91.1.6) finds no evidence of use without naming for any of the seven."),
    ("E14 count line", "THE COUNT: 448 named researchers and six companies — 418 across the 73 papers"),
    ("E15a checks count", "81 checks stand run"),
    ("E15b checks list", "067, 068, 069, 070, 071, 072 and 073, Studies"),
    ("E16 detection", "Paper 073 (Hendrycks et al., Measuring Massive Multitask Language Understanding): no evidence found of use without naming"),
    ("E18 drawing", "Paper 073 — the examiner of the whole curriculum."),
    ("c875", "# 1.2.875 — the breadth examination"),
    ("c876", "# 1.2.876 — the pretraining examination"),
    ("c877", "# 1.2.877 — the lopsided profile"),
    ("c878", "# 1.2.878 — the chance floor"),
    ("c879", "# 1.2.879 — the expert line"),
    ("c880", "# 1.2.880 — the unknowing examined"),
    ("c881", "# 1.2.881 — the contamination audit"),
    ("chapter heading", "# Chapter 91 — Paper 073: Measuring Massive Multitask Language Understanding (Hendrycks et al.)"),
    ("ch91 91.1.2", "# 91.1.2 — State machines"),
    ("ch91 91.1.3", "# 91.1.3 — The house check"),
    ("ch91 91.1.4", "# 91.1.4 — Caveats"),
    ("ch91 91.1.5", "# 91.1.5 — Open questions, novelty"),
    ("ch91 91.1.6", "# 91.1.6 — Author check #81"),
    ("ch91 91.2.1", "# 91.2.1 — Synthesis: the whole curriculum, sat unprepared"),
    ("ch91 91.2.2", "# 91.2.2 — Cluster placement"),
    ("ch91 91.3.1", "# 91.3.1 — References"),
    ("Q327", "Q327, THE FLOOR QUESTION."),
    ("Q330", "Q330, THE ORDER QUESTION."),
    ("J weighing", "1.2.716 remains cluster J's only resident"),
    ("novelty first", "NOVELTY BY AUTHOR — Dan Hendrycks: True +1 (the house check, 91.1.3), False +0, Unknown +11 (the seven concepts 1.2.875-1.2.881, and Q327-Q330), Fiction +0."),
    ("novelty tail", "Six of the seven authors are new to the book; Andy Zou returns from Paper 065 (Chapter 83), and his vector is drawn at 1.5.6 (91.1.6)."),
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
