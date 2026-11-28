#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 072 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p072/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v86 (after Paper 072, 2026-11-25)"),
    ("E2 narrative append", "The examination country gains its founding for mathematics"),
    ("E3 source index", "Paper 072 — Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2 — Chapter 90."),
    ("E4 ledger", "Paper 072 (Cobbe et al., Training Verifiers to Solve Math Word Problems) entered seven concepts"),
    ("E4b ledger returning", "seven return from Paper 070, their vectors drawn at this filing from that chapter's delta carried forward."),
    ("E5 concept map count", "CLUSTERS (874 canonical concepts after Paper 072)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE TRAINED JUDGE: THE KEY THAT TEACHES A MODEL TO GRADE (Paper 072, Chapter 90; its eighth paper)"),
    ("E6b AY standoff tail", "they reach back to Chapter 56, whose bibliography queued the paper, and to Chapter 88, which filed seven of its authors first."),
    ("E8 machines", "Paper 072's machines (Chapter 90): the verifier-training machine"),
    ("E9 tally", "After Paper 072: 272 state machines are held (235 stated, 37 inferred)."),
    ("E10 reference append", "Cobbe, Kosaraju, Bavarian, Chen, Jun, Kaiser, Plappert, Tworek, Hilton, Nakano, Hesse & Schulman, 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2 — Chapter 90."),
    ("E11 standoff count", "and so on to 90.3.1 — 89 of them"),
    ("E12 path", "Paper 072 — Training Verifiers to Solve Math Word Problems (Cobbe et al.), filed as Chapter 90: cluster AY extended to eight papers"),
    ("E12b path NEXT", "NEXT: the next restructuring pass falls due at Paper 080 or 880 canonical concepts; questions stand open at Q326."),
    ("E13 researchers", "PAPER 072 — Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser,"),
    ("E13b seven score line", "NOVELTY SCORE (first drawing 2026-11-14; last updated 2026-11-25), each of the seven: True 1, False 0, Unknown 22, Fiction 0"),
    ("E13c researchers tail", "The author check (#80, 90.1.6) finds no evidence of use without naming for any of the twelve."),
    ("E14 count line", "THE COUNT: 442 named researchers and six companies — 411 across the 72 papers"),
    ("E15a checks count", "80 checks stand run"),
    ("E15b checks list", "067, 068, 069, 070, 071 and 072, Studies"),
    ("E16 detection", "Paper 072 (Cobbe et al., Training Verifiers to Solve Math Word Problems): no evidence found of use without naming"),
    ("E18 drawing", "Paper 072 — the examiner who taught a judge."),
    ("c868", "# 1.2.868 — the worked examination"),
    ("c869", "# 1.2.869 — the trained verifier"),
    ("c870", "# 1.2.870 — the ranked selection"),
    ("c871", "# 1.2.871 — the token-level judge"),
    ("c872", "# 1.2.872 — the answer-only label"),
    ("c873", "# 1.2.873 — the coverage collapse"),
    ("c874", "# 1.2.874 — the calculator annotation"),
    ("chapter heading", "# Chapter 90 — Paper 072: Training Verifiers to Solve Math Word Problems (Cobbe et al.)"),
    ("ch90 90.1.2", "# 90.1.2 — State machines"),
    ("ch90 90.1.3", "# 90.1.3 — The house check"),
    ("ch90 90.1.4", "# 90.1.4 — Caveats"),
    ("ch90 90.1.5", "# 90.1.5 — Open questions, novelty"),
    ("ch90 90.1.6", "# 90.1.6 — Author check #80"),
    ("ch90 90.2.1", "# 90.2.1 — Synthesis: the key that teaches a judge"),
    ("ch90 90.2.2", "# 90.2.2 — Cluster placement"),
    ("ch90 90.3.1", "# 90.3.1 — References"),
    ("Q323", "Q323, THE UNSPENT VALUE QUESTION."),
    ("Q326", "Q326, THE COVERAGE QUESTION."),
    ("J weighing", "1.2.716 remains cluster J's only resident"),
    ("novelty first", "NOVELTY BY AUTHOR — Karl Cobbe: True +1 (the house check, 90.1.3), False +0, Unknown +11 (the seven concepts 1.2.868-1.2.874, and Q323-Q326), Fiction +0."),
    ("novelty tail", "Five of the twelve authors are new to the book; seven return from Paper 070 (Chapter 88), and their vectors are drawn at 1.5.6 (90.1.6)."),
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
