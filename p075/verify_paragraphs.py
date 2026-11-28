#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 075 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/thirst-quest/p075/phaseA.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v89 (after Paper 075, 2026-11-25)"),
    ("E2 narrative append", "The examination country gains its largest small table"),
    ("E3 source index", "Paper 075 — Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2 — Chapter 93."),
    ("E4 ledger", "Paper 075 (Sakaguchi et al., WinoGrande: An Adversarial Winograd Schema Challenge at Scale) entered seven concepts"),
    ("E4b ledger no-restructure", "No restructuring falls due: the count stands at 895 canonical concepts, and Pass #41 set the next trigger at Paper 085 or 900 concepts."),
    ("E5 concept map count", "CLUSTERS (895 canonical concepts after Paper 075)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE TWIN SCHEMA: THE WINOGRAD CHALLENGE AT SCALE (Paper 075, Chapter 93; its eleventh paper)"),
    ("E6b AY standoff tail", "they reach back to Chapter 56, whose bibliography queued the paper, and forward to Chapter 92, whose paper cites it."),
    ("E8 machines", "Paper 075's machines (Chapter 93): the crowdsourcing machine"),
    ("E9 tally", "After Paper 075: 282 state machines are held (245 stated, 37 inferred)."),
    ("E10 reference append", "Sakaguchi, Le Bras, Bhagavatula & Choi, 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2 — Chapter 93."),
    ("E11 standoff count", "and so on to 93.3.1 — 92 of them"),
    ("E12 path", "Paper 075 — WinoGrande: An Adversarial Winograd Schema Challenge at Scale (Sakaguchi et al.), filed as Chapter 93: cluster AY extended to eleven papers"),
    ("E12b path NEXT", "NEXT: the next restructuring pass falls due at Paper 085 or 900 canonical concepts; questions stand open at Q339."),
    ("E13 researchers", "PAPER 075 — Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, Yejin Choi"),
    ("E13b researchers drawing", "each of the two: True 1, False 0, Unknown 23, Fiction 0"),
    ("E13c researchers tail", "The author check (#83, 93.1.6) finds no evidence of use without naming for any of the four."),
    ("E14 count line", "THE COUNT: 455 named researchers and six companies — 425 across the 75 papers"),
    ("E15a checks count", "83 checks stand run"),
    ("E15b checks list", "067, 068, 069, 070, 071, 072, 073, 074 and 075, Studies"),
    ("E16 detection", "Paper 075 (Sakaguchi et al., WinoGrande: An Adversarial Winograd Schema Challenge at Scale): no evidence found of use without naming"),
    ("E18 drawing", "Paper 075 — the factory of twins."),
    ("E19 revision 884 head", "REVISED at Paper 075 (Chapter 93), 2026-11-25: the filter this scroll names from its PIQA instance is AfLite"),
    ("E19 revision 884 tail", "the bias removed is one model's portrait, here RoBERTa's."),
    ("c889", "# 1.2.889 — the twin schema"),
    ("c890", "# 1.2.890 — the trigger word"),
    ("c891", "# 1.2.891 — the broken twin"),
    ("c892", "# 1.2.892 — the residue release"),
    ("c893", "# 1.2.893 — the wrong-reasons score"),
    ("c894", "# 1.2.894 — the seeded topic"),
    ("c895", "# 1.2.895 — the polarity pattern"),
    ("chapter heading", "# Chapter 93 — Paper 075: WinoGrande: An Adversarial Winograd Schema Challenge at Scale (Sakaguchi et al.)"),
    ("ch93 93.1.2", "# 93.1.2 — State machines"),
    ("ch93 93.1.3", "# 93.1.3 — The house check"),
    ("ch93 93.1.4", "# 93.1.4 — Caveats"),
    ("ch93 93.1.5", "# 93.1.5 — Open questions, novelty"),
    ("ch93 93.1.6", "# 93.1.6 — Author check #83"),
    ("ch93 93.2.1", "# 93.2.1 — Synthesis: the pair that cancels itself"),
    ("ch93 93.2.2", "# 93.2.2 — Cluster placement"),
    ("ch93 93.3.1", "# 93.3.1 — References"),
    ("Q335", "Q335, THE TEN PROBLEMS."),
    ("Q339", "Q339, THE TRANSFER QUESTION."),
    ("J weighing", "1.2.716 remains cluster J's only resident"),
    ("novelty first", "NOVELTY BY AUTHOR — Keisuke Sakaguchi: True +1 (the house check, 93.1.3), False +0, Unknown +12 (the seven concepts 1.2.889-1.2.895, and Q335-Q339), Fiction +0."),
    ("novelty tail", "Le Bras and Choi return from Paper 074, and their vectors are drawn in this chapter's researchers entry (93.1.6)."),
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
