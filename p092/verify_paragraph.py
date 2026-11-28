#!/usr/bin/env python3
"""Paragraph rule for Paper 090: every anchored edit's
marker sentence, every new concept's head and every
chapter scroll's head must stand in the built phext.
Mirrors verify_paragraph.py of the predecessor pass."""
import sys

raw = open('/home/hatch/workspace/research-tracker/research.phext', 'rb').read().decode('utf-8')
flat = raw.replace('\n', ' ')

MARKERS = [
    ("E1", "# World-model narrative — v104 (after Paper 090, 2026-11-25)"),
    ("E2", "Hundred-and-eighth walk: the deduction at its source (Paper 090, Chapter 108)."),
    ("E3", "Paper 090 — H. Hecht and J. L. Taylor, 'A remark on Casselman's comparison theorem'"),
    ("E4", "Paper 090 — H. Hecht and J. L. Taylor (1998), 'A remark on Casselman's comparison theorem'"),
    ("E5", "CLUSTERS (1016 canonical concepts after Paper 090)"),
    ("E6", "Paper 090 extends the cluster (Chapter 108): 1.2.1008 Casselman's comparison theorem at a minimal parabolic"),
    ("E7", "Paper 090's machines (Chapter 108): the minimal globalization functor"),
    ("E8", "# 1.6.5 — The tally at Paper 090"),
    ("E9", "Paper 090's frontier (108.3.1): eight references — one already queued"),
    ("E10", "and so on to 108.3.1 — 107 of them"),
    ("E11", "20. Paper 090 (Chapter 108) — H. Hecht and J. L. Taylor, 'A remark on Casselman's comparison theorem'"),
    ("E12", "PAPER 090 — Henryk Hecht and Joseph L. Taylor (two authors; the check splits"),
    ("E13", "THE COUNT: 489 named researchers and six companies — 459 across the 90 papers and Fringe F001; 38 named for the studies"),
    ("E14", "S002 and the long tail of Study S005. 98 checks stand run"),
    ("E15", "087, 088, 089 and 090, Studies"),
    ("E16", "— and Paper 090's split (Henryk Hecht and Joseph L. Taylor"),
    ("E17", "Paper 090 draws no vectors and updates none. Joseph L. Taylor enters undrawn"),
    ("108.1.1", "# Chapter 108 — Paper 090: A remark on Casselman's comparison theorem (Hecht and Taylor)"),
    ("108.1.2", "# 108.1.2 — The formal core: two globalizations, one reduction"),
    ("108.1.3", "# 108.1.3 — House check: what the held text closes"),
    ("108.1.4", "# 108.1.4 — Caveats"),
    ("108.1.5", "# 108.1.5 — Open questions left by Paper 090"),
    ("108.1.6", "# 108.1.6 — Author check #98: Hecht and Taylor against the record"),
    ("108.2.1", "# 108.2.1 — Synthesis: the deduction at its source [synthesis]"),
    ("108.2.2", "# 108.2.2 — Cluster placement: AR extended; J weighed and not joined; no revision"),
    ("108.3.1", "# 108.3.1 — References (8) and the frontier"),
    ("1.2.1008", "Concept: Casselman's comparison theorem at a minimal parabolic"),
    ("1.2.1009", "Concept: the two canonical globalizations"),
    ("1.2.1010", "Concept: the minimal-globalization comparison"),
    ("1.2.1011", "Concept: the reduction between globalizations"),
    ("1.2.1012", "Concept: the principal-series reduction"),
    ("1.2.1013", "Concept: generalized principal series"),
    ("1.2.1014", "Concept: the u-homology as a finite-dimensional module"),
    ("1.2.1015", "Concept: the remark's scope"),
    ("1.2.1016", "Concept: the unpublished theorem's proof state in 1998"),
    ("Q403", "Q403. The principal-series case (the unheld remainder)."),
    ("Q407", "Q407. The footnote's claim (1.2.1015)."),
    ("NEXT", "NEXT: Paper 091 stands at queue rank 61"),
]

fails = 0
for tag, marker in MARKERS:
    ok = marker in flat
    print(('PASS ' if ok else 'FAIL ') + tag + ' | ' + marker[:64])
    fails += 0 if ok else 1
print()
print(f'{len(MARKERS) - fails}/{len(MARKERS)} markers stand')
sys.exit(1 if fails else 0)
