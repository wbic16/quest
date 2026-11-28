#!/usr/bin/env python3
"""Paragraph rule for Paper 084: every anchored edit's marker
sentence grep-verified in the built phext; table printed."""
import sys
t = open("/home/hatch/workspace/research-tracker/research.phext", encoding="utf-8").read()
flat = " ".join(t.split())
markers = [
    ("E1 narrative title", "# World-model narrative — v98 (after Paper 084, 2026-11-25)"),
    ("E2 narrative append", "Hundred-and-second walk: the mention that named a proof (Paper 084, Chapter 102)"),
    ("E3 source index", "Paper 084 — Li, Liu & Yu, 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2, 2021 — Chapter 102."),
    ("E4 ledger", "Paper 084 — Ning Li, Gang Liu & Jun Yu (2021), 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2"),
    ("E5 concept count", "CLUSTERS (953 canonical concepts after Paper 084)"),
    ("E6 cluster AR", "Paper 084 extends the cluster (Chapter 102): 1.2.947 Casselman's comparison theorem at the minimal parabolic;"),
    ("E7 machines", "Paper 084's machines (Chapter 102): the two-filtration descent machine (the comparison descended along the Bruhat filtration to one Bruhat cell"),
    ("E8 tally head", "# 1.6.5 — The tally at Paper 084"),
    ("E8 tally count", "THE REGISTRY: 2,198 entries. True 644 (stipulated 454, verified 190);"),
    ("E9 reference area", "Paper 084's frontier (102.3.1): twenty- two references — nine already queued (ranks 56, 58, 59, 60, 61, 63, 64, 65,"),
    ("E10 standoff count", "and so on to 102.3.1 — 101 of them"),
    ("E11 path entry", "14. Paper 084 (Chapter 102) — Li, Liu & Yu, 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2:"),
    ("E11 path NEXT", "NEXT: the next restructuring pass falls due at Paper 100 or 960 canonical concepts; the next paper is Paper 085; questions stand open at Q379."),
    ("E12 researchers", "PAPER 084 — Ning Li, Gang Liu & Jun Yu (three authors; Ning Li and Gang Liu new to the book; Jun Yu already standing, Paper 036)."),
    ("E13 count line", "THE COUNT: 479 named researchers and six companies — 451 across the 84 papers"),
    ("E14 checks count", "S002 and the long tail of Study S005. 92 checks stand run"),
    ("E15 checks list", "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083 and 084, Studies"),
    ("E16 detection", "— and Paper 084's none (Li and Liu: new names to the book, no prior standing to check against beyond the archive and the web; Yu: standing in the book since Paper 036 as its co-author — the repeat check at this filing run entire"),
    ("E17 drawing", "Paper 084 draws no vectors and updates none. Ning Li and Gang Liu enter undrawn, awaiting a first drawing of their own."),
    ("C 1.2.947", "# 1.2.947 — Casselman's comparison theorem at the minimal parabolic"),
    ("C 1.2.948", "# 1.2.948 — The closedness theorem"),
    ("C 1.2.949", "# 1.2.949 — The Casselman-Jacquet module: the locally nilpotent part"),
    ("C 1.2.950", "# 1.2.950 — Exactness of the Casselman-Jacquet functor on the Bruhat sequences"),
    ("C 1.2.951", "# 1.2.951 — The regular-density form of the cell's Jacquet module"),
    ("C 1.2.952", "# 1.2.952 — The transversal degree filtration and the Bruhat filtration of I(sigma)"),
    ("C 1.2.953", "# 1.2.953 — The scalar comparison on a nilpotent homogeneous space"),
    ("Ch 102.1.1", "# Chapter 102 — Paper 084: A proof of Casselman's comparison theorem (Li, Liu & Yu)"),
    ("Ch 102.1.2", "# 102.1.2 — The formal core: four stated machines"),
    ("Ch 102.1.3", "# 102.1.3 — House check: what the held text closes"),
    ("Ch 102.1.4", "# 102.1.4 — Caveats"),
    ("Ch 102.1.5", "# 102.1.5 — Open questions, and novelty by author"),
    ("Ch 102.1.6", "# 102.1.6 — Author check #92: Li, Liu & Yu"),
    ("Ch 102.2.1", "# 102.2.1 — Synthesis: the prior case, filed [synthesis]"),
    ("Ch 102.2.2", "# 102.2.2 — Cluster placement: AR extended; J weighed a thirty-first time"),
    ("Ch 102.3.1", "# 102.3.1 — References and the frontier"),
]
bad = 0
for name, m in markers:
    hit = m in flat
    print(("FOUND   " if hit else "MISSING ") + name)
    bad += (not hit)
print(f"{len(markers)-bad}/{len(markers)} markers present")
sys.exit(1 if bad else 0)
