#!/usr/bin/env python3
"""The paragraph rule for Paper 100: every anchored edit's marker
verified in the built phext, per-edit table printed. A missing or
duplicated marker stops the pass before the solver leg."""
import pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

scrolls = {c: t for c, t in parse('/home/hatch/workspace/thirst-quest/p102/first-build.phext')}
flat = '\n'.join(scrolls.values())

MARKERS = [
 ('E1a narrative head', 'v114 (after Paper 100'),
 ('E1b P100 appended', 'Hundred-and-eighteenth walk'),
 ('E2 source index', "Paper 100 — Kaidi Wu and Jun Yu, 'Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture', arXiv:2606.12288 (2026) — Chapter 118."),
 ('E3 paper ledger', "Paper 100 — Kaidi Wu and Jun Yu (2026), 'Canonical Bernstein-Zelevinsky"),
 ('E4 clusters header', 'CLUSTERS (1098 canonical concepts after Paper 100)'),
 ('E5 cluster AR', "The cluster's comparison country, filed twentieth."),
 ('E6 machines', "Paper 100's machine (Chapter 118)"),
 ('E7 tally', 'THE REGISTRY: 2,487 entries. True 676'),
 ('E9 references', "Paper 100's frontier (118.3.1)"),
 ('E10 standoff', 'and so on to 118.3.1 — 117 of them'),
 ('E11a path entry', '30. Paper 100 (Chapter 118)'),
 ('E11b path NEXT', 'the next paper is Paper 101; questions stand open at Q457'),
 ('E12 researchers', 'PAPER 100 — Kaidi Wu and Jun Yu'),
 ('E13 count line', 'THE COUNT: 498 named researchers and six companies — 468'),
 ('E15a checks count', '108 checks stand run'),
 ('E15b checks list', '098, 099 and 100, Studies S004,'),
 ('E16 detection', "Paper 100's case (Kaidi Wu and Jun Yu"),
 ('E17 drawing', 'No author enters with this filing — Kaidi Wu and Jun Yu both already stand'),
 ('C 1.2.1086', 'Concept: the algebraic complete'),
 ('C 1.2.1087', 'Concept: the globalization functor'),
 ('C 1.2.1088', 'Concept: formal Verma modules'),
 ('C 1.2.1089', 'Concept: the homological\ncomparison under the spectral'),
 ('C 1.2.1090', 'Concept: the comparison conjecture'),
 ('C 1.2.1091', "Concept: the spectral\ndecomposition — Paper 100's"),
 ('C 1.2.1092', 'Concept: the canonical'),
 ('C 1.2.1093', 'Concept: exactness of the\nderivative functors'),
 ('C 1.2.1094', 'Concept: the pairing on highest'),
 ('C 1.2.1095', 'Concept: homogeneity and the'),
 ('C 1.2.1096', 'Concept: the twisted Jacquet\nfunctor at an open orbit'),
 ('C 1.2.1097', 'Concept: transitivity of the'),
 ('C 1.2.1098', "Concept: the counter-example at\nthe spectral sequence's boundary"),
 ('Ch 118 head', '# Chapter 118 — Paper 100'),
 ('Ch 118.1.3', 'Thirty-two checkfile'),
 ('Ch 118.1.5 Q453', 'Q453. The remainder of Q180'),
 ('Ch 118.1.6', 'The hundred-and-eighth check'),
 ('Ch 118.2.1', 'the descendant that answers'),
 ('Ch 118.3.1 ranks', 'Sixteen are new, and take\nwould-be ranks 845-860 in'),
]
bad = 0
for label, m in MARKERS:
    n = flat.count(m)
    ok = n == 1
    bad += 0 if ok else 1
    print(f"{'OK ' if ok else 'BAD'} {label}: {n}")
print('PARAGRAPH RULE:', 'ALL OK' if not bad else f'{bad} BAD')
sys.exit(1 if bad else 0)
