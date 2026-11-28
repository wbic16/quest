#!/usr/bin/env python3
"""Paper 096 paragraph rule: every anchored edit's marker
sentence, every concept first line, and every chapter
scroll head must stand in the built phext exactly once."""
import pathlib

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p098')
T = D / 'texts'
flat = ' '.join((D / 'first-build.phext').read_text(encoding='utf-8').split())

def body(p): return p.read_text(encoding='utf-8').rstrip('\n')
def firstline(p): return ' '.join(body(p).split('\n')[0].split())

markers = [
    ('E1', '# World-model narrative — v110 (after Paper 096, 2026-11-25)'),
    ('E2', 'Hundred-and-fourteenth walk: the'),
    ('E3', "Paper 096 — J. T. Stafford and N. R. Wallach, 'The restriction of admissible"),
    ('E4', "Paper 096 — J. T. Stafford and N. R. Wallach (1982), 'The restriction of admissible"),
    ('E5', 'CLUSTERS (1069 canonical concepts after Paper 096)'),
    ('E6', 'Paper 096 extends the cluster (Chapter 114)'),
    ('E7', "Paper 096's machine (Chapter 114): the property-(n) descent"),
    ('E8', '# 1.6.5 — The tally at Paper 096'),
    ('E9', "Paper 096's frontier (114.3.1): ten references"),
    ('E10', 'and so on to 114.3.1 — 113 of them'),
    ('E11a', '26. Paper 096 (Chapter 114) —'),
    ('E11b', 'Paper 097; questions stand open at Q437.'),
    ('E12', 'PAPER 096 — J. T. Stafford and N. R. Wallach (two authors'),
    ('E13', 'THE COUNT: 493 named researchers and six companies — 463'),
    ('E14', '104 checks stand run'),
    ('E15', '092, 093, 094, 095 and 096, Studies'),
    ('E16', "— and Paper 096's case (J. T. Stafford"),
    ('E17', 'Paper 096 draws no vectors and updates none. J. T. Stafford enters'),
]
for n in range(1065, 1070):
    m = firstline(T / f'c{n}.txt')
    if n == 1068:
        # c1068's first line is a prefix of c1065's head;
        # the full head, across the wrap, is the marker
        # (the book renders fraktur in plain letters
        # throughout — zero fraktur glyphs stand in it)
        m = 'Concept: property (n) for (sl(n, F), so(n, F)), and the subrepresentation'
    markers.append((f'c{n}', m))
for name in ['ch114_11', 'ch114_12', 'ch114_13', 'ch114_14', 'ch114_15',
             'ch114_16', 'ch114_21', 'ch114_22', 'ch114_31']:
    markers.append((name, firstline(T / f'{name}.txt')))

bad = 0
for label, m in markers:
    c = flat.count(m)
    if c != 1: bad += 1
    print(f'{label}: {c} {"OK" if c == 1 else "FAIL"} | {m[:64]}')
print(f'\n{len(markers)} markers: {len(markers) - bad} verified, {bad} failures')
