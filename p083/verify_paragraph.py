#!/usr/bin/env python3
"""Paragraph rule for Paper 082: every anchored edit's marker
sentence grep-verified in the built phext; table printed."""
import sys
t = open("/home/hatch/workspace/research-tracker/research.phext", encoding="utf-8").read()
flat = " ".join(t.split())
markers = [
    ("E1 narrative title", "# World-model narrative — v96 (after Paper 082, 2026-11-25)"),
    ("E2 narrative append", "Hundredth walk: the foundation under the comparison (Paper 082, Chapter 100)"),
    ("E3 source index", "Paper 082 — Chan, Wu, Yu & Zhang, 'Stability of the smooth Casselman-Jacquet functor', arXiv:2606.06243v2, 2026 — Chapter 100."),
    ("E4 ledger", "Paper 082 — Kei Yuen Chan, Kaidi Wu, Jun Yu and Hongfeng Zhang (2026), 'Stability of the smooth Casselman-Jacquet functor', arXiv:2606.06243v2"),
    ("E5 concept count", "CLUSTERS (938 canonical concepts after Paper 082)"),
    ("E6 cluster AR", "Paper 082 extends the cluster (Chapter 100): 1.2.931 the smooth Casselman-Jacquet functors;"),
    ("E7 machines", "Paper 082's machines (Chapter 100): the closure-filtration machine (filter by closed subspaces, quotient by inverse limit,"),
    ("E8 tally head", "# 1.6.5 — The tally at Paper 082"),
    ("E8 tally count", "THE REGISTRY: 2,165 entries. True 640 (stipulated 454, verified 186);"),
    ("E9 reference area", "Paper 082's frontier (100.3.1): thirty-seven references — nine already queued by the citing chapter's own frontier"),
    ("E10 standoff count", "and so on to 100.3.1 — 99 of them"),
    ("E11 path entry", "12. Paper 082 (Chapter 100) — Chan, Wu, Yu & Zhang, 'Stability of the smooth Casselman-Jacquet functor', arXiv:2606.06243v2:"),
    ("E11 path NEXT", "NEXT: the next restructuring pass falls due at Paper 095 or 940 canonical concepts; the next paper is Paper 083; questions stand open at Q370."),
    ("E12 researchers", "PAPER 082 — Kei Yuen Chan, Kaidi Wu and Hongfeng Zhang (three authors; new to the book as researchers), and Jun Yu (already standing, Paper 036)."),
    ("E13 count line", "THE COUNT: 477 named researchers and six companies — 448 across the 82 papers and Fringe F001; 38 named for the studies"),
    ("E14 checks count", "S002 and the long tail of Study S005. 90 checks stand run"),
    ("E15 checks list", "073, 074, 075, 076, 077, 078, 079, 080, 081 and 082, Studies"),
    ("E16 detection", "— and Paper 082's four (Chan, Wu and Zhang: new as researchers, their full names nowhere in the book before this filing —"),
    ("E17 drawing", "Paper 082 draws no vectors and updates none. Kei Yuen Chan, Kaidi Wu and Hongfeng Zhang enter new, undrawn:"),
    ("C 1.2.931", "# 1.2.931 — The smooth Casselman-Jacquet functors"),
    ("C 1.2.932", "# 1.2.932 — Stability of the Casselman-Jacquet submodule"),
    ("C 1.2.933", "# 1.2.933 — The seminorm family on the Casselman-Jacquet quotient"),
    ("C 1.2.934", "# 1.2.934 — Surjectivity onto the Casselman-Jacquet quotient"),
    ("C 1.2.935", "# 1.2.935 — The Artin-Rees lemma for Casselman-Wallach representations"),
    ("C 1.2.936", "# 1.2.936 — Globalization of the partial Casselman-Jacquet functors"),
    ("C 1.2.937", "# 1.2.937 — Phi^- is Hausdorff"),
    ("C 1.2.938", "# 1.2.938 — The real Bernstein-Zelevinsky filtration"),
    ("Ch 100.1.1", "# Chapter 100 — Paper 082: Stability of the smooth Casselman-Jacquet functor (Chan, Wu, Yu & Zhang)"),
    ("Ch 100.1.2", "# 100.1.2 — The formal core: four stated machines"),
    ("Ch 100.1.3", "# 100.1.3 — House check: what the held text closes"),
    ("Ch 100.1.4", "# 100.1.4 — Caveats"),
    ("Ch 100.1.5", "# 100.1.5 — Open questions, and novelty by author"),
    ("Ch 100.1.6", "# 100.1.6 — Author check #90: Chan, Wu, Yu & Zhang"),
    ("Ch 100.2.1", "# 100.2.1 — Synthesis: the spent theorem, filed at its source [synthesis]"),
    ("Ch 100.2.2", "# 100.2.2 — Cluster placement: AR extended; J weighed a twenty-ninth time"),
    ("Ch 100.3.1", "# 100.3.1 — References and the frontier"),
]
bad = 0
for name, m in markers:
    hit = m in flat
    print(("FOUND   " if hit else "MISSING ") + name)
    bad += (not hit)
print(f"{len(markers)-bad}/{len(markers)} markers present")
sys.exit(1 if bad else 0)
