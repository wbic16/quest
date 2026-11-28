#!/usr/bin/env python3
"""Paragraph rule for Paper 087: every anchored edit's marker
sentence, taken from the pass's own edit/concept/chapter files
(asserted present in its source file first), must stand in the
built phext. A missing marker stops the pass before the solver
leg."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/thirst-quest/p089/texts")
built = pathlib.Path(
    "/home/hatch/workspace/research-tracker/research.phext"
).read_text(encoding="utf-8")

# (marker, source file it must be quoted from; None = literal edit)
CASES = [
    ("v101 (after Paper 087", None),
    ("Hundred-and-fifth walk: the", "edit_narrative87.txt"),
    ("Paper 087 — Avraham Aizenbud and Dmitry Gourevitch, 'Schwartz functions", "edit_srcindex87.txt"),
    ("Paper 087 — Avraham", "edit_ledger87.txt"),
    ("CLUSTERS (984 canonical concepts after Paper 087)", None),
    ("Paper 087 extends the cluster (Chapter", "edit_ar87.txt"),
    ("Paper 087's machines (Chapter 105)", "edit_machines87.txt"),
    ("# 1.6.5 — The tally at Paper 087", "edit_tally87.txt"),
    ("Paper 087's frontier (105.3.1)", "edit_ref87.txt"),
    ("and so on to 105.3.1 — 104 of them", None),
    ("17. Paper 087 (Chapter 105)", "edit_path87.txt"),
    ("Pass #46 stands", "edit_path87.txt"),
    ("PAPER 087 — Avraham Aizenbud", "edit_researchers87.txt"),
    ("THE COUNT: 484 named researchers", None),
    ("95 checks stand run", None),
    ("086 and 087, Studies", None),
    ("#95: NO EVIDENCE", "edit_detection87.txt"),
    ("Paper 087 draws no vectors and updates", "edit_drawing87.txt"),
    ("# 1.2.974 — Schwartz functions on a Nash manifold", "c974.txt"),
    ("# 1.2.975 — Tempered functions on a Nash manifold", "c975.txt"),
    ("# 1.2.976 — Generalized Schwartz functions", "c976.txt"),
    ("# 1.2.977 — The restricted topology", "c977.txt"),
    ("# 1.2.978 — Nash differential operators", "c978.txt"),
    ("# 1.2.979 — Extension by zero of Schwartz functions", "c979.txt"),
    ("# 1.2.980 — The characterization of Schwartz functions on an open subset", "c980.txt"),
    ("# 1.2.981 — The tempered partition of unity", "c981.txt"),
    ("# 1.2.982 — Extension from closed Nash submanifolds", "c982.txt"),
    ("# 1.2.983 — The filtration of supported generalized sections", "c983.txt"),
    ("# 1.2.984 — The Nash tubular neighborhood", "c984.txt"),
    ("# Chapter 105 — Paper 087", "ch105_11.txt"),
    ("# 105.1.2 — The formal core", "ch105_12.txt"),
    ("# 105.1.3 — House check", "ch105_13.txt"),
    ("# 105.1.4 — Caveats", "ch105_14.txt"),
    ("# 105.1.5 — Open questions", "ch105_15.txt"),
    ("# 105.1.6 — Author check #95", "ch105_16.txt"),
    ("# 105.2.1 — Synthesis", "ch105_21.txt"),
    ("# 105.2.2 — Cluster placement", "ch105_22.txt"),
    ("# 105.3.1 — References (13)", "ch105_31.txt"),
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
