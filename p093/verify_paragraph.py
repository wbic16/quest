#!/usr/bin/env python3
"""Paragraph rule for Paper 091: every anchored edit's marker
and every new scroll's head must stand in the built phext."""
import sys

raw = open('/home/hatch/workspace/research-tracker/research.phext',
           encoding='utf-8').read()
markers = [
    ('E1', 'v105 (after Paper 091, 2026-11-25)'),
    ('E2', 'Hundred-and-ninth walk: the theorem'),
    ('E3', "Boston, MA, 1992 — Chapter 109."),
    ('E4', "cluster AR's eleventh paper, on"),
    ('E5', 'CLUSTERS (1025 canonical concepts after Paper 091)'),
    ('E6', 'Paper 091 extends the cluster (Chapter'),
    ('E7', "Paper 091's machines (Chapter 109):"),
    ('E8', '# 1.6.5 — The tally at Paper 091'),
    ('E9', "Paper 091's frontier (109.3.1):"),
    ('E10', 'and so on to 109.3.1 — 108 of them'),
    ('E11', '21. Paper 091 (Chapter 109) — Nolan'),
    ('E12', 'PAPER 091 — Nolan R. Wallach (one author;'),
    ('E13', 'across the 91 papers and Fringe F001; 38 named for the studies'),
    ('E14', '99 checks stand run'),
    ('E15', '089, 090 and 091, Studies'),
    ('E16', "— and Paper 091's case (Nolan R."),
    ('E17', 'Paper 091 draws no vectors and updates'),
    ('109.1.1', '# Chapter 109 — Paper 091: Real Reductive Groups II (Wallach)'),
    ('109.1.2', '# 109.1.2 — The formal core: one theorem, two completions'),
    ('109.1.3', '# 109.1.3 — House check: what the held record closes'),
    ('109.1.4', '# 109.1.4 — Caveats'),
    ('109.1.5', '# 109.1.5 — Open questions left by Paper 091'),
    ('109.1.6', '# 109.1.6 — Author check #99: Wallach against the record'),
    ('109.2.1', '# 109.2.1 — Synthesis: the theorem at its source [synthesis]'),
    ('109.2.2', '# 109.2.2 — Cluster placement: AR extended; J weighed and not joined; no revision'),
    ('109.3.1', '# 109.3.1 — References (15) and the frontier'),
    ('1.2.1017', 'Concept: the Casselman-Wallach'),
    ('1.2.1018', 'Concept: the maximal globalization,'),
    ('1.2.1019', 'Concept: the minimal globalization,'),
    ('1.2.1020', 'Concept: goodness — the property of'),
    ('1.2.1021', 'Concept: the automatic continuity'),
    ('1.2.1022', 'Concept: moderate growth and the'),
    ('1.2.1023', "Concept: the theorem's nonlinear"),
    ('1.2.1024', 'Concept: the theory of the leading'),
    ('1.2.1025', 'Concept: the Plancherel chapter and'),
]
bad = 0
for name, m in markers:
    ok = m in raw
    print(('PASS' if ok else 'MISS'), name, '::', m[:64])
    bad += 0 if ok else 1
print(f'{len(markers) - bad}/{len(markers)} markers stand')
sys.exit(1 if bad else 0)
