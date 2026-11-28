#!/usr/bin/env python3
"""Paragraph rule for Paper 098: every anchored edit's marker
sentence must occur exactly once in the built phext (flattened
basis). A missing or doubled marker stops the pass before the
solver leg."""
import pathlib, sys

P = pathlib.Path('/home/hatch/workspace/thirst-quest/p100/first-build.phext')
flat = ' '.join(P.read_text(encoding='utf-8').split())

MARKERS = [
 ('E1 narrative', "Ninety-eighth walk: the queue's"),
 ('E2 source index', 'Paper 098 — W. Casselman and M. S. Osborne,'),
 ('E3 paper ledger', 'Paper 098 — W. Casselman and M. S. Osborne (1978),'),
 ('E4 clusters header', 'CLUSTERS (1075 canonical concepts after Paper 098)'),
 ('E5 cluster AR', 'Paper 098 extends the cluster (Chapter 116): 1.2.1074'),
 ('E6 machines', "Paper 098's machine (Chapter 116): the restriction to"),
 ('E7 tally', 'THE REGISTRY: 2,446 entries. True 672 (stipulated 454, verified 218)'),
 ('E9 references', "Paper 098's frontier (116.3.1): the paper's own bibliography is not held"),
 ('E10 standoff', 'and so on to 116.3.1 — 115 of them'),
 ('E11 path', '28. Paper 098 (Chapter 116) — W. Casselman and M. S. Osborne,'),
 ('E12 researchers', 'PAPER 098 — William Casselman and M. Scott Osborne (two authors;'),
 ('E13 researchers count', 'THE COUNT: 496 named researchers and six companies — 466'),
 ('E15a checks count', '106 checks stand run'),
 ('E15b checks list', '096, 097 and 098, Studies S004,'),
 ('E16 detection cases', "Paper 098's case (William Casselman and M. Scott Osborne:"),
 ('E17 drawing', 'Paper 098 draws no vectors and updates none. M. Scott Osborne enters'),
 ('Ch 116 head', '# Chapter 116 — Paper 098: The restriction of admissible representations to n (Casselman & Osborne)'),
 ('116.1.2', '# 116.1.2 — The formal core'),
 ('116.1.3', '# 116.1.3 — The house check'),
 ('116.1.4', '# 116.1.4 — Caveats'),
 ('116.1.5', '# 116.1.5 — Open questions left by Paper 098'),
 ('116.1.6', '# 116.1.6 — Author check #106: Casselman & Osborne'),
 ('116.2.1', '# 116.2.1 — Synthesis: the third leg of the sentence [synthesis]'),
 ('116.2.2', '# 116.2.2 — Cluster placement'),
 ('116.3.1', '# 116.3.1 — References and the frontier'),
 ('c1074', 'Concept: finite generation over U(n) — the restriction theorem'),
 ('c1075', 'Concept: the restriction to n — the founding passage of Paper'),
 ('Q447', "Q447. The corollary's two dresses (1.2.1074)."),
]

bad = 0
for label, m in MARKERS:
    n = flat.count(m)
    print(f'{"PASS" if n == 1 else "FAIL"} {label}: {n}')
    bad += (n != 1)
print(f'\n{len(MARKERS) - bad}/{len(MARKERS)} markers exactly once')
sys.exit(1 if bad else 0)
