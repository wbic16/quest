#!/usr/bin/env python3
"""Paragraph rule for Paper 086: every anchored edit's marker
sentence, taken from the pass's own edit/concept/chapter files
(asserted present in its source file first), must stand in the
built phext. A missing marker stops the pass before the solver
leg."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/thirst-quest/p088/texts")
built = pathlib.Path(
    "/home/hatch/workspace/research-tracker/research.phext"
).read_text(encoding="utf-8")

# (marker, source file it must be quoted from; None = literal edit)
CASES = [
    ("v100 (after Paper 086", None),
    ("Hundred-and-fourth walk: the", "edit_narrative86.txt"),
    ("Paper 086 — Noriyuki Abe, 'Generalized Jacquet modules", "edit_srcindex86.txt"),
    ("Paper 086 — Noriyuki", "edit_ledger86.txt"),
    ("CLUSTERS (973 canonical concepts after Paper 086)", None),
    ("Paper 086 extends the cluster (Chapter", "edit_ar86.txt"),
    ("Paper 086's machines (Chapter 104)", "edit_machines86.txt"),
    ("# 1.6.5 — The tally at Paper 086", "edit_tally86.txt"),
    ("Paper 086's frontier (104.3.1)", "edit_ref86.txt"),
    ("and so on to 104.3.1 — 103 of them", None),
    ("16. Paper 086 (Chapter 104)", "edit_path86.txt"),
    ("falls due at Paper 105 or 980", "edit_path86.txt"),
    ("PAPER 086 — Noriyuki Abe", "edit_researchers86.txt"),
    ("THE COUNT: 482 named researchers", None),
    ("94 checks stand run", None),
    ("085 and 086, Studies", None),
    ("#94: NO EVIDENCE", "edit_detection86.txt"),
    ("Paper 086 draws no vectors and updates", "edit_drawing86.txt"),
    ("# 1.2.962 — The generalized Jacquet modules", "c962.txt"),
    ("# 1.2.963 — The Bruhat filtration by support", "c963.txt"),
    ("# 1.2.964 — The orbitwise model", "c964.txt"),
    ("# 1.2.965 — The pairing integral's meromorphic continuation", "c965.txt"),
    ("# 1.2.966 — The deformation and pole removal", "c966.txt"),
    ("# 1.2.967 — The nonvanishing criterion", "c967.txt"),
    ("# 1.2.968 — The generalized twisting functor", "c968.txt"),
    ("# 1.2.969 — The successive-quotient theorem", "c969.txt"),
    ("# 1.2.970 — The dual transport", "c970.txt"),
    ("# 1.2.971 — The Whittaker dimension formulas", "c971.txt"),
    ("# 1.2.972 — The finite-dimensional collapse", "c972.txt"),
    ("# 1.2.973 — The polynomial-density characterization", "c973.txt"),
    ("# Chapter 104 — Paper 086", "ch104_11.txt"),
    ("# 104.1.2 — The formal core", "ch104_12.txt"),
    ("# 104.1.3 — House check", "ch104_13.txt"),
    ("# 104.1.4 — Caveats", "ch104_14.txt"),
    ("# 104.1.5 — Open questions", "ch104_15.txt"),
    ("# 104.1.6 — Author check #94", "ch104_16.txt"),
    ("# 104.2.1 — Synthesis", "ch104_21.txt"),
    ("# 104.2.2 — Cluster placement", "ch104_22.txt"),
    ("# 104.3.1 — References (20)", "ch104_31.txt"),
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
