#!/usr/bin/env python3
"""The paragraph rule for Paper 099: every anchored edit's marker
verified in the built phext, per-edit table printed. A missing or
duplicated marker stops the pass before the solver leg."""
import pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

scrolls = {c: t for c, t in parse('/home/hatch/workspace/thirst-quest/p101/first-build.phext')}
flat = '\n'.join(scrolls.values())

MARKERS = [
 ('E1a narrative head', 'v113 (after Paper 099'),
 ('E1b P097 restored', 'Hundred-and-fifteenth walk'),
 ('E1b P098 kept', "Ninety-eighth walk: the queue"),
 ('E1b P099 appended', 'Hundred-and-seventeenth walk'),
 ('E2 source index', "Paper 099 — A. Borel and J. Tits, 'Groupes réductifs', Publications Mathématiques de l'IHÉS 27 (1965), 55-151 — Chapter 117."),
 ('E3 paper ledger', "Paper 099 — A. Borel and J. Tits (1965), 'Groupes réductifs'"),
 ('E4 clusters header', 'CLUSTERS (1085 canonical concepts after Paper 099)'),
 ('E5 cluster AR', "The cluster's relative ground, filed nineteenth."),
 ('E6 machines', "Paper 099's machine (Chapter 117)"),
 ('E7 tally', 'THE REGISTRY: 2,465 entries. True 674'),
 ('E9 references', "Paper 099's frontier (117.3.1)"),
 ('E10 standoff', 'and so on to 117.3.1 — 116 of them'),
 ('E11a path entry', '29. Paper 099 (Chapter 117)'),
 ('E11b path NEXT', 'the next paper is Paper 100; questions stand open at Q452'),
 ('E12 researchers', 'PAPER 099 — Armand Borel and Jacques Tits'),
 ('E13 count line', 'THE COUNT: 498 named researchers and six companies — 468'),
 ('E15a checks count', '107 checks stand run'),
 ('E15b checks list', '097, 098 and 099, Studies S004,'),
 ('E16 detection', "Paper 099's case (Armand Borel and Jacques Tits"),
 ('E17 drawing', 'Armand Borel and Jacques Tits enter with this filing.'),
 ('C 1.2.1076', 'Concept: the k-roots'),
 ('C 1.2.1077', 'Concept: the relative Weyl group'),
 ('C 1.2.1078', 'Concept: quasi-closed sets of'),
 ('C 1.2.1079', 'Concept: the product decomposition'),
 ('C 1.2.1080', 'Concept: Levi decompositions over'),
 ('C 1.2.1081', 'Concept: conjugacy over k'),
 ('C 1.2.1082', 'Concept: the standard parabolic\nk-subgroups'),
 ('C 1.2.1083', 'Concept: the Bruhat decomposition'),
 ('C 1.2.1084', 'Concept: the maximal split'),
 ('C 1.2.1085', 'Concept: the relative diagram'),
 ('Ch 117 head', '# Chapter 117 — Paper 099'),
 ('Ch 117.1.3', 'work entire. Thirty-two checkfile'),
 ('Ch 117.1.5 Q448', 'Q448. The spent proposition'),
 ('Ch 117.1.6', 'The hundred-and-seventh check'),
 ('Ch 117.2.1', 'silently presupposes. For eighteen'),
 ('Ch 117.3.1 ranks', 'would-be ranks 805-844'),
]
bad = 0
for label, m in MARKERS:
    n = flat.count(m)
    ok = n == 1
    bad += 0 if ok else 1
    print(f"{'OK ' if ok else 'BAD'} {label}: {n}")
print('PARAGRAPH RULE:', 'ALL OK' if not bad else f'{bad} BAD')
sys.exit(1 if bad else 0)
