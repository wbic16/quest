#!/usr/bin/env python3
"""Paragraph rule for Paper 085: every anchored edit's marker
sentence, taken from the pass's own edit/concept/chapter files
(asserted present in its source file first), must stand in the
built phext. A missing marker stops the pass before the solver
leg."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/thirst-quest/p086/texts")
built = pathlib.Path(
    "/home/hatch/workspace/research-tracker/research.phext"
).read_text(encoding="utf-8")

# (marker, source file it must be quoted from; None = literal edit)
CASES = [
    ("v99 (after Paper 085", None),
    ("Hundred-and-third walk: the homology", "edit_narrative85.txt"),
    ("Paper 085 — Yangyang Chen & Binyong Sun", "edit_srcindex85.txt"),
    ("Chen & Binyong Sun (2021;", "edit_ledger85.txt"),
    ("CLUSTERS (961 canonical concepts after Paper 085)", None),
    ("Paper 085 extends the cluster (Chapter", "edit_ar85.txt"),
    ("Paper 085's machines (Chapter 103)", "edit_machines85.txt"),
    ("# 1.6.5 — The tally at Paper 085", "edit_tally85.txt"),
    ("Paper 085's frontier (103.3.1)", "edit_ref85.txt"),
    ("and so on to 103.3.1 — 102 of them", None),
    ("15. Paper 085 (Chapter 103)", "edit_path85.txt"),
    ("Restructuring Pass #45 stands", "edit_path85.txt"),
    ("PAPER 085 — Yangyang Chen & Binyong Sun", "edit_researchers85.txt"),
    ("THE COUNT: 481 named researchers", None),
    ("93 checks stand run", None),
    ("084 and 085, Studies", None),
    ("Check #93: NO EVIDENCE", "edit_detection85.txt"),
    ("Paper 085 draws no vectors and updates", "edit_drawing85.txt"),
    ("# 1.2.954 — Schwartz homology", "c954.txt"),
    ("# 1.2.955 — The coinvariant identity", "c955.txt"),
    ("# 1.2.956 — The category Smod_G", "c956.txt"),
    ("# 1.2.957 — Shapiro's lemma", "c957.txt"),
    ("# 1.2.958 — Tempered vector bundles", "c958.txt"),
    ("# 1.2.959 — Borel's lemma", "c959.txt"),
    ("# 1.2.960 — The automatic extension theorems", "c960.txt"),
    ("# 1.2.961 — The vanishing criterion", "c961.txt"),
    ("# Chapter 103 — Paper 085", "ch103_11.txt"),
    ("# 103.1.2 — The formal core", "ch103_12.txt"),
    ("# 103.1.3 — House check", "ch103_13.txt"),
    ("# 103.1.4 — Caveats", "ch103_14.txt"),
    ("# 103.1.5 — Open questions", "ch103_15.txt"),
    ("# 103.1.6 — Author check #93", "ch103_16.txt"),
    ("# 103.2.1 — Synthesis", "ch103_21.txt"),
    ("# 103.2.2 — Cluster placement", "ch103_22.txt"),
    ("# 103.3.1 — References (32)", "ch103_31.txt"),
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
