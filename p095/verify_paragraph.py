#!/usr/bin/env python3
"""Paragraph rule for Paper 093: every anchored edit's
marker sentence, every new concept head, and every new
chapter head must stand in the built phext. A missing
marker stops the pass before the solver leg."""
import pathlib, sys

built = pathlib.Path(
    '/home/hatch/workspace/research-tracker/research.phext'
).read_text(encoding='utf-8')

markers = [
    ('E1', '# World-model narrative — v107 (after Paper 093, 2026-11-25)'),
    ('E2', 'Hundred-and-eleventh walk: the'),
    ('E3', "Paper 093 — W. Casselman, 'Canonical extensions of Harish-Chandra modules to representations of G', Canadian Journal of Mathematics, vol. 41, no. 3, 1989, pp. 385-438 — Chapter 111."),
    ('E4', "cluster AR's thirteenth paper, on the full text"),
    ('E5', 'CLUSTERS (1044 canonical concepts after Paper 093)'),
    ('E6', '1.2.1044 the asymptotic expansion of matrix coefficients — the globalization theorem at its source'),
    ('E7', "Paper 093's machines (Chapter 111): the n-adic completion procedure"),
    ('E8', '# 1.6.5 — The tally at Paper 093'),
    ('E9', "Paper 093's frontier (111.3.1): forty references"),
    ('E10', 'and so on to 111.3.1 — 110 of them'),
    ('E11', 'NEXT: the next restructuring pass\n(Pass #49) falls due before Paper\n094, on the 1,040 crossing'),
    ('E12', 'PAPER 093 — William Casselman (one author; the check records a standing, not an entry'),
    ('E13', 'across the 93 papers and Fringe F001; 38 named for the studies'),
    ('E14', 'S002 and the long tail of Study S005. 101 checks stand run'),
    ('E15', '089, 090, 091, 092 and 093, Studies'),
    ('E16', "— and Paper 093's case (William Casselman: an author already standing in the book from Paper 089"),
    ('E17', 'Paper 093 draws no vectors and updates none. William Casselman stands already drawn from Paper 089'),
]
for n in range(1034, 1045):
    markers.append((f'c{n}', f'Concept:'))
for name, head in [
    ('ch111_11', '# Chapter 111 — Paper 093: Canonical Extensions of Harish-Chandra Modules to Representations of G (Casselman)'),
    ('ch111_12', '# 111.1.2 — The formal core: the globalization at its source'),
    ('ch111_13', '# 111.1.3 — House check: the identification closes on the citing records; the theorem stands in the text'),
    ('ch111_14', '# 111.1.4 — Caveats'),
    ('ch111_15', '# 111.1.5 — Open questions left by Paper 093'),
    ('ch111_16', '# 111.1.6 — Author check #101: Casselman'),
    ('ch111_21', '# 111.2.1 — Synthesis: the theorem its citers spend in a clause [synthesis]'),
    ('ch111_22', '# 111.2.2 — Cluster placement: AR extended; J weighed and not joined; no revision'),
    ('ch111_31', '# 111.3.1 — References (40) and the frontier'),
]:
    markers.append((name, head))

# concept heads individually (the generic 'Concept:' above is
# replaced by each concept's own name line)
concept_heads = {
    1034: "Concept: moderate growth, the paper's\nform",
    1035: 'Concept: the Harish-Chandra\nrepresentation of G',
    1036: 'Concept: readability — a Harish-\nChandra module has matrix',
    1037: 'Concept: the n-adic completion and\nits dual',
    1038: 'Concept: the large G-extension',
    1039: 'Concept: the small G-extension and\nthe canonical injection',
    1040: 'Concept: Frobenius extensions',
    1041: 'Concept: regularity',
    1042: 'Concept: the main theorem — every\nHarish-Chandra module is regular',
    1043: 'Concept: the matrix-coefficient\nextensions',
    1044: 'Concept: the asymptotic expansion of\nmatrix coefficients',
}
markers = [(l, m) for l, m in markers if not l.startswith('c1')]
markers += [(f'c{n}', h) for n, h in concept_heads.items()]

bad = 0
for label, m in markers:
    ok = m in built
    print(('PASS' if ok else 'MISS'), label, '::', m[:64].replace('\n', ' '))
    bad += 0 if ok else 1
print('markers:', len(markers), 'missing:', bad)
sys.exit(1 if bad else 0)
