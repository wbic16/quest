#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 070 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p070/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v84 (after Paper 070, 2026-11-25)"),
    ("E2 narrative append", "The examination country gains its founding table for code"),
    ("E3 source index", "Paper 070 — Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2 — Chapter 88."),
    ("E4 ledger", "Paper 070 (Chen et al., Evaluating Large Language Models Trained on Code) entered seven concepts"),
    ("E4b ledger trigger", "the count stands at 860 canonical concepts, the line Pass #39 set (Paper 075 or 860 concepts)"),
    ("E5 concept map count", "CLUSTERS (860 canonical concepts after Paper 070)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE ANSWER KEY: THE MEASURE AS A FIXED TABLE (Paper 070, Chapter 88; its sixth paper)"),
    ("E6b AY standoff tail", "they reach back to Chapter 56, whose bibliography queued the paper."),
    ("E8 machines", "Paper 070's machines (Chapter 88): the HumanEval grading machine"),
    ("E9 tally", "After Paper 070: 266 state machines are held (229 stated, 37 inferred)."),
    ("E10 reference append", "Chen, Tworek, Jun, Yuan, Pinto, Kaplan, Edwards, Burda, Joseph,"),
    ("E10b reference tail", "McCandlish, Sutskever & Zaremba, 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2 — Chapter 88."),
    ("E11 standoff count", "and so on to 88.3.1 — 87 of them"),
    ("E12 path", "Paper 070 — Evaluating Large Language Models Trained on Code (Chen et al.), filed as Chapter 88: cluster AY extended to six papers"),
    ("E12b path NEXT", "860 canonical concepts reach the 860 line set by Pass #39, and the restructure runs as its own pass; the next paper trigger stands at Paper 075; questions stand open at Q318."),
    ("E13 researchers", "PAPER 070 — Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan,"),
    ("E13b researchers tail", "The author check (#78, 88.1.6) finds no evidence of use without naming for any of the fifty-eight."),
    ("E14 count line", "THE COUNT: 427 named researchers and six companies — 388 across the 70 papers"),
    ("E15a checks count", "78 checks stand run"),
    ("E15b checks list", "067, 068, 069 and 070, Studies"),
    ("E16 detection", "Paper 070 (Chen et al., Evaluating Large Language Models Trained on Code): no evidence found of use without naming"),
    ("E18 drawing", "Paper 070 — the examiner who would not read the answers."),
    ("c854", "# 1.2.854 — the executed verdict"),
    ("c855", "# 1.2.855 — pass@k"),
    ("c856", "# 1.2.856 — the hand-written examination"),
    ("c857", "# 1.2.857 — the sandbox"),
    ("c858", "# 1.2.858 — the oracle-free choice"),
    ("c859", "# 1.2.859 — the chain decay"),
    ("c860", "# 1.2.860 — the withheld capability"),
    ("chapter heading", "# Chapter 88 — Paper 070: Evaluating Large Language Models Trained on Code (Chen et al.)"),
    ("ch88 88.1.2", "# 88.1.2 — State machines"),
    ("ch88 88.1.3", "# 88.1.3 — The house check"),
    ("ch88 88.1.4", "# 88.1.4 — Caveats"),
    ("ch88 88.1.5", "# 88.1.5 — Open questions, novelty"),
    ("ch88 88.1.6", "# 88.1.6 — Author check #78"),
    ("ch88 88.2.1", "# 88.2.1 — Synthesis: the founding filed after the audit"),
    ("ch88 88.2.2", "# 88.2.2 — Cluster placement"),
    ("ch88 88.3.1", "# 88.3.1 — References"),
    ("Q315", "Q315, THE ORACLE GAP QUESTION."),
    ("Q318", "Q318, THE HAND QUESTION."),
    ("novelty first", "NOVELTY BY AUTHOR — Mark Chen: True +1 (the house check, 88.1.3), False +0, Unknown +11 (the seven concepts 1.2.854-1.2.860, and Q315-Q318), Fiction +0."),
    ("novelty last", "NOVELTY BY AUTHOR — Wojciech Zaremba: True +1, False +0, Unknown +11, Fiction +0."),
    ("novelty tail", "All fifty-eight authors are new to the book; their vectors are drawn at 1.5.6 (88.1.6)."),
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
