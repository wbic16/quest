#!/usr/bin/env python3
"""Paragraph rule for Paper 088: every anchored edit's marker
sentence, taken from the pass's own edit/concept/chapter files
(asserted present in its source file first), must stand in the
built phext. A missing marker stops the pass before the solver
leg."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/thirst-quest/p090/texts")
built = pathlib.Path(
    "/home/hatch/workspace/research-tracker/research.phext"
).read_text(encoding="utf-8")

CASES = [
    ("v102 (after Paper 088", None),
    ("Hundred-and-sixth walk: the", "edit_narrative88.txt"),
    ("Paper 088 — David A. Vogan Jr., 'Unitary representations", "edit_srcindex88.txt"),
    ("Paper 088 — David A.", "edit_ledger88.txt"),
    ("CLUSTERS (996 canonical concepts after Paper 088)", None),
    ("Paper 088 extends the cluster (Chapter", "edit_ar88.txt"),
    ("Paper 088's machines (Chapter 106)", "edit_machines88.txt"),
    ("# 1.6.5 — The tally at Paper 088", "edit_tally88.txt"),
    ("Paper 088's frontier (106.3.1)", "edit_ref88.txt"),
    ("and so on to 106.3.1 — 105 of them", None),
    ("18. Paper 088 (Chapter 106)", "edit_path88.txt"),
    ("Paper 089; questions stand open at", "edit_path88.txt"),
    ("PAPER 088 — David A. Vogan Jr.", "edit_researchers88.txt"),
    ("THE COUNT: 485 named researchers", None),
    ("96 checks stand run", None),
    ("087 and 088, Studies", None),
    ("#96: NO EVIDENCE", "edit_detection88.txt"),
    ("Paper 088 draws no vectors and updates", "edit_drawing88.txt"),
    ("# 1.2.985 — The four canonical globalizations", "c985.txt"),
    ("# 1.2.986 — The unitarity problem", "c986.txt"),
    ("# 1.2.987 — Casselman-Wallach norm canonicity", "c987.txt"),
    ("# 1.2.988 — The sequence-space globalizations", "c988.txt"),
    ("# 1.2.989 — Real parabolic induction in the compact picture", "c989.txt"),
    ("# 1.2.990 — The measurable complex partial flag variety", "c990.txt"),
    ("# 1.2.991 — The maximal Hausdorff quotient", "c991.txt"),
    ("# 1.2.992 — Cohomological parabolic induction, the maximal form", "c992.txt"),
    ("# 1.2.993 — The dominance transfer theorem", "c993.txt"),
    ("# 1.2.994 — Serre duality for Dolbeault cohomology", "c994.txt"),
    ("# 1.2.995 — Cohomological induction with compact supports, the minimal form", "c995.txt"),
    ("# 1.2.996 — Invariant Hermitian forms as cohomology classes", "c996.txt"),
    ("# Chapter 106 — Paper 088", "ch106_11.txt"),
    ("# 106.1.2 — The formal core", "ch106_12.txt"),
    ("# 106.1.3 — House check", "ch106_13.txt"),
    ("# 106.1.4 — Caveats", "ch106_14.txt"),
    ("# 106.1.5 — Open questions", "ch106_15.txt"),
    ("# 106.1.6 — Author check #96", "ch106_16.txt"),
    ("# 106.2.1 — Synthesis", "ch106_21.txt"),
    ("# 106.2.2 — Cluster placement", "ch106_22.txt"),
    ("# 106.3.1 — References (24)", "ch106_31.txt"),
]
bad = 0
for marker, srcfile in CASES:
    if srcfile is not None:
        src = (P / srcfile).read_text(encoding="utf-8")
        assert marker in src, f"marker not in its source file: {marker}"
    n = built.count(marker)
    print(("FOUND  " if n >= 1 else "MISSING") + f" x{n}  {marker}")
    if n < 1: bad += 1
print(f"{len(CASES)-bad}/{len(CASES)} markers found")
sys.exit(1 if bad else 0)
