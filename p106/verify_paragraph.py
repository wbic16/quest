#!/usr/bin/env python3
"""The paragraph rule for Paper 101: every anchored edit's marker
verified in the built phext, per-edit table printed. A missing or
duplicated marker stops the pass before the solver leg."""
import pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

scrolls = {c: t for c, t in parse('/home/hatch/workspace/thirst-quest/p106/first-build.phext')}
flat = '\n'.join(scrolls.values())

MARKERS = [
 ('E1a narrative head', 'v115 (after Paper 101'),
 ('E1b P101 appended', 'Hundred-and-nineteenth walk'),
 ('E2 source index', "Paper 101 — Fei Pu, 'Ergodicity, CLT and asymptotic maximum of the Airy_1 process', Bernoulli 31 (2025), no. 4, 2624-2648; arXiv:2311.11217 (2023) — Chapter 119."),
 ('E3 paper ledger', "Paper 101 — Fei Pu (2025), 'Ergodicity, CLT and asymptotic maximum of the Airy_1 process', Bernoulli 31, no. 4, 2624-2648 (arXiv:2311.11217v3)"),
 ('E4 clusters header', 'CLUSTERS (1106 canonical concepts after Paper 101)'),
 ('E5 cluster AQ', "The cluster's extremes country, filed second."),
 ('E5b foundation scroll', '# 1.3.382 — association'),
 ('E5c foundations ledger', 'foundation 1.3.382 — association.'),
 ('E6 machines', "Paper 101's machine (Chapter 119)"),
 ('E7 tally', 'THE REGISTRY: 2,505 entries. True 679'),
 ('E9 references', "Paper 101's frontier (119.3.1)"),
 ('E10 standoff', 'and so on to 119.3.1 — 118 of them'),
 ('E11a path entry', '31. Paper 101 (Chapter 119)'),
 ('E11b path NEXT', 'the next paper is Paper 102; questions stand open at Q461'),
 ('E12 researchers', 'PAPER 101 — Fei Pu (one author'),
 ('E12b Pu novelty line', 'Unknown 31,\nFiction 0. The opening balance was drawn\nfirst, at (0, 0, 0, 0): no work of hers'),
 ('E13 count line', 'across the 101 papers and Fringe F001'),
 ('E15a checks count', '109 checks stand run'),
 ('E15b checks list', '099, 100 and 101, Studies S004,'),
 ('E16 detection', "Paper 101's case (Fei Pu"),
 ('E17 drawing', "Fei Pu's vector, drawn at Paper 035 (True 0, False 0, Unknown 18, Fiction 0), moves on this filing's increments"),
 ('C 1.2.1099', 'Concept: the association of the\nAiry_1 process — Paper 101\'s'),
 ('C 1.2.1100', 'Concept: the association transfer'),
 ('C 1.2.1101', "Concept: Newman's inequality —"),
 ('C 1.2.1102', 'Concept: the\ncharacteristic-function'),
 ('C 1.2.1103', 'Concept: ergodicity and the'),
 ('C 1.2.1104', 'Concept: the Poisson limit theorem'),
 ('C 1.2.1105', 'Concept: the first-order law of'),
 ('C 1.2.1106', 'Concept: the Airy_2 maximum bounds'),
 ('Ch 119 head', '# Chapter 119 — Paper 101'),
 ('Ch 119.1.3', '23 declarations in the harness'),
 ('Ch 119.1.5 Q461', 'Q461.\nThe separation scale (1.2.1104):'),
 ('Ch 119.1.6', 'Author check #109: Fei Pu'),
 ('Ch 119.2.1', 'the ground under the fluctuation'),
 ('Ch 119.3.1 heading', 'six standing in the queue under four records, twenty-nine new'),
]
bad = 0
for label, m in MARKERS:
    n = flat.count(m)
    ok = n == 1
    bad += 0 if ok else 1
    print(f"{'OK ' if ok else 'BAD'} {label}: {n}")
print('PARAGRAPH RULE:', 'ALL OK' if not bad else f'{bad} BAD')
sys.exit(1 if bad else 0)
