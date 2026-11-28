#!/usr/bin/env python3
"""Paragraph rule for Paper 089: every anchored edit's marker
sentence, taken from the pass's own edit/concept/chapter files
(asserted present in its source file first), must stand in the
built phext. A missing marker stops the pass before the solver
leg."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/thirst-quest/p091/texts")
built = pathlib.Path(
    "/home/hatch/workspace/research-tracker/research.phext"
).read_text(encoding="utf-8")

CASES = [
    ("v103 (after Paper 089", None),
    ("Hundred-and-seventh walk: the", "edit_narrative89.txt"),
    ("Paper 089 — W. Casselman, H. Hecht and D. Milicic, 'Bruhat filtrations and Whittaker vectors for real groups'", "edit_srcindex89.txt"),
    ("Paper 089 — W. Casselman, H. Hecht", "edit_ledger89.txt"),
    ("CLUSTERS (1007 canonical concepts after Paper 089)", None),
    ("Paper 089 extends the cluster (Chapter", "edit_ar89.txt"),
    ("Paper 089's machines (Chapter 107)", "edit_machines89.txt"),
    ("# 1.6.5 — The tally at Paper 089", "edit_tally89.txt"),
    ("Paper 089's frontier (107.3.1)", "edit_ref89.txt"),
    ("and so on to 107.3.1 — 106 of them", None),
    ("19. Paper 089 (Chapter 107)", "edit_path89.txt"),
    ("is Paper 090; questions stand open", "edit_path89.txt"),
    ("PAPER 089 — William Casselman, Henryk Hecht and Dragan Milicic", "edit_researchers89.txt"),
    ("THE COUNT: 488 named researchers", None),
    ("97 checks stand run", None),
    ("088 and 089, Studies", None),
    ("NO EVIDENCE (107.1.6)", "edit_detection89.txt"),
    ("Paper 089 draws no vectors and updates", "edit_drawing89.txt"),
    ("# 1.2.997 — The relative Schwartz space and tempered distributions", "c997.txt"),
    ("# 1.2.998 — Tempered distributions supported on a submanifold, and the transversal degree", "c998.txt"),
    ("# 1.2.999 — The stratification filtration and its graded object", "c999.txt"),
    ("# 1.2.1000 — The Bruhat filtration of the smooth principal series", "c1000.txt"),
    ("# 1.2.1001 — The graded pieces over a Bruhat cell", "c1001.txt"),
    ("# 1.2.1002 — The twisted regular representation and its homology", "c1002.txt"),
    ("# 1.2.1003 — The dual vanishing and the one-dimensional Whittaker homology", "c1003.txt"),
    ("# 1.2.1004 — Whittaker vectors for smooth principal series", "c1004.txt"),
    ("# 1.2.1005 — The restriction isomorphism to the open cell", "c1005.txt"),
    ("# 1.2.1006 — The sheaf of Whittaker vectors and the holomorphic continuation of Jacquet integrals", "c1006.txt"),
    ("# 1.2.1007 — The Whittaker functor and its exactness", "c1007.txt"),
    ("# Chapter 107 — Paper 089", "ch107_11.txt"),
    ("# 107.1.2 — The formal core", "ch107_12.txt"),
    ("# 107.1.3 — House check", "ch107_13.txt"),
    ("# 107.1.4 — Caveats", "ch107_14.txt"),
    ("# 107.1.5 — Open questions", "ch107_15.txt"),
    ("# 107.1.6 — Author check #97", "ch107_16.txt"),
    ("# 107.2.1 — Synthesis", "ch107_21.txt"),
    ("# 107.2.2 — Cluster placement", "ch107_22.txt"),
    ("# 107.3.1 — References (30)", "ch107_31.txt"),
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
