#!/usr/bin/env python3
"""Paragraph rule for Paper 083: every anchored edit's marker
sentence grep-verified in the built phext; table printed."""
import sys
t = open("/home/hatch/workspace/research-tracker/research.phext", encoding="utf-8").read()
flat = " ".join(t.split())
markers = [
    ("E1 narrative title", "# World-model narrative — v97 (after Paper 083, 2026-11-25)"),
    ("E2 narrative append", "Hundred-and-first walk: the cited manuscript, filed (Paper 083, Chapter 101)"),
    ("E3 source index", "Paper 083 — Xiao, 'Equivariant extension of I_N-finite tempered distributions on real flag varieties', arXiv:2611.27202v1, 2026 — Chapter 101."),
    ("E4 ledger", "Paper 083 — Junyan Xiao (2026), 'Equivariant extension of I_N-finite tempered distributions on real flag varieties', arXiv:2611.27202v1"),
    ("E5 concept count", "CLUSTERS (946 canonical concepts after Paper 083)"),
    ("E6 cluster AR", "Paper 083 extends the cluster (Chapter 101): 1.2.939 the equivariant extension theorem;"),
    ("E7 machines", "Paper 083's machines (Chapter 101): the orbit induction machine (extend on one orbit, lift through the finite orbit filtration"),
    ("E8 tally head", "# 1.6.5 — The tally at Paper 083"),
    ("E8 tally count", "THE REGISTRY: 2,182 entries. True 642 (stipulated 454, verified 188);"),
    ("E9 reference area", "Paper 083's frontier (101.3.1): sixteen references — six already queued (ranks 54, 56, 57, 59, 63, 144)"),
    ("E10 standoff count", "and so on to 101.3.1 — 100 of them"),
    ("E11 path entry", "13. Paper 083 (Chapter 101) — Xiao, 'Equivariant extension of I_N-finite tempered distributions on real flag varieties', arXiv:2611.27202v1:"),
    ("E11 path NEXT", "NEXT: Restructuring Pass #44 stands due before Paper 084 — the 940-concept line set by Pass #43 was crossed at this filing (946 canonical concepts); the next paper is Paper 084; questions stand open at Q375."),
    ("E12 researchers", "PAPER 083 — Junyan Xiao (one author; already standing, Paper 036)."),
    ("E13 count line", "THE COUNT: 477 named researchers and six companies — 449 across the 83 papers"),
    ("E14 checks count", "S002 and the long tail of Study S005. 91 checks stand run"),
    ("E15 checks list", "073, 074, 075, 076, 077, 078, 079, 080, 081, 082 and 083, Studies"),
    ("E16 detection", "— and Paper 083's one (Xiao: standing in the book since Paper 036 as its co- author — the repeat check at this filing run entire"),
    ("E17 drawing", "Paper 083 draws no vectors and updates none. Junyan Xiao stands already drawn by Paper 036's filing,"),
    ("C 1.2.939", "# 1.2.939 — The equivariant extension theorem"),
    ("C 1.2.940", "# 1.2.940 — The normal presentation"),
    ("C 1.2.941", "# 1.2.941 — Polynomial densities on the fibre"),
    ("C 1.2.942", "# 1.2.942 — The comparison factor"),
    ("C 1.2.943", "# 1.2.943 — Mellin continuation with Nash coefficients"),
    ("C 1.2.944", "# 1.2.944 — Good parameters"),
    ("C 1.2.945", "# 1.2.945 — Pole removal along the orbit filtration"),
    ("C 1.2.946", "# 1.2.946 — Coefficient lifting with support"),
    ("Ch 101.1.1", "# Chapter 101 — Paper 083: Equivariant extension of I_N-finite tempered distributions on real flag varieties (Xiao)"),
    ("Ch 101.1.2", "# 101.1.2 — The formal core: four stated machines"),
    ("Ch 101.1.3", "# 101.1.3 — House check: what the held text closes"),
    ("Ch 101.1.4", "# 101.1.4 — Caveats"),
    ("Ch 101.1.5", "# 101.1.5 — Open questions, and novelty by author"),
    ("Ch 101.1.6", "# 101.1.6 — Author check #91: Xiao"),
    ("Ch 101.2.1", "# 101.2.1 — Synthesis: the cited manuscript, filed [synthesis]"),
    ("Ch 101.2.2", "# 101.2.2 — Cluster placement: AR extended; J weighed a thirtieth time"),
    ("Ch 101.3.1", "# 101.3.1 — References and the frontier"),
]
bad = 0
for name, m in markers:
    hit = m in flat
    print(("FOUND   " if hit else "MISSING ") + name)
    bad += (not hit)
print(f"{len(markers)-bad}/{len(markers)} markers present")
sys.exit(1 if bad else 0)
