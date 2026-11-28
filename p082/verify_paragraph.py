#!/usr/bin/env python3
"""Paragraph rule for Paper 081: every anchored edit's marker
sentence grep-verified in the built phext; table printed."""
import sys
t = open("/home/hatch/workspace/research-tracker/research.phext", encoding="utf-8").read()
flat = " ".join(t.split())
markers = [
    ("E1 narrative title", "# World-model narrative — v95 (after Paper 081, 2026-11-25)"),
    ("E2 narrative append", "Ninety-ninth walk: the authority behind the borrowed clause (Paper 081, Chapter 99)"),
    ("E3 source index", "Paper 081 — Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997 — Chapter 99."),
    ("E4 ledger", "Paper 081 — Donald E. Stokes (1997), 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press (released August 1, 1997;"),
    ("E5 concept count", "CLUSTERS (930 canonical concepts after Paper 081)"),
    ("E6 cluster AS", "Paper 081 extends the cluster (Chapter 99): 1.2.927 Pasteur's quadrant;"),
    ("E7 machines", "Paper 081's machines (Chapter 99): the quadrant classifier (two questions — understanding? use? —"),
    ("E8 tally head", "# 1.6.5 — The tally at Paper 081"),
    ("E8 tally count", "THE REGISTRY: 2,148 entries. True 638 (stipulated 454, verified 184);"),
    ("E9 reference area", "Paper 081's frontier (99.3.1) is un-walked, and the record says so:"),
    ("E10 standoff count", "and so on to 99.3.1 — 98 of them"),
    ("E11 path entry", "11. Paper 081 (Chapter 99) — Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997:"),
    ("E11 path NEXT", "NEXT: the next restructuring pass falls due at Paper 095 or 940 canonical concepts; the next paper is Paper 082; questions stand open at Q365."),
    ("E12 researchers", "PAPER 081 — Donald E. Stokes (one author; new to the book as a researcher)."),
    ("E13 count line", "THE COUNT: 474 named researchers and six companies — 444 across the 81 papers and Fringe F001; 38 named for the studies"),
    ("E14 checks count", "S002 and the long tail of Study S005. 89 checks stand run"),
    ("E15 checks list", "073, 074, 075, 076, 077, 078, 079, 080 and 081, Studies"),
    ("E16 detection", "— and Paper 081's one (Stokes: new as a researcher, his surname standing once in the book before this filing —"),
    ("E17 drawing", "Paper 081 draws no vectors and updates none. Donald E. Stokes enters new, undrawn:"),
    ("C 1.2.927", "# 1.2.927 — Pasteur's quadrant"),
    ("C 1.2.928", "# 1.2.928 — use-inspired basic research"),
    ("C 1.2.929", "# 1.2.929 — the linear model"),
    ("C 1.2.930", "# 1.2.930 — the renewed compact"),
    ("Ch 99.1.1", "# Chapter 99 — Paper 081: Pasteur's Quadrant: Basic Science and Technological Innovation (Stokes)"),
    ("Ch 99.1.2", "# 99.1.2 — The formal core: three stated machines"),
    ("Ch 99.1.3", "# 99.1.3 — House check: what the held text closes"),
    ("Ch 99.1.4", "# 99.1.4 — Caveats"),
    ("Ch 99.1.5", "# 99.1.5 — Open questions, and novelty by author"),
    ("Ch 99.1.6", "# 99.1.6 — Author check #89: Stokes"),
    ("Ch 99.2.1", "# 99.2.1 — Synthesis: the source of the borrowed clause [synthesis]"),
    ("Ch 99.2.2", "# 99.2.2 — Cluster placement: AS extended; J weighed a twenty-eighth time"),
    ("Ch 99.3.1", "# 99.3.1 — References and the frontier"),
]
bad = 0
for name, m in markers:
    hit = m in flat
    print(("FOUND   " if hit else "MISSING ") + name)
    bad += (not hit)
print(f"{len(markers)-bad}/{len(markers)} markers present")
sys.exit(1 if bad else 0)
