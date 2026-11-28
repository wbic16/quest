#!/usr/bin/env python3
"""Paper 097 paragraph rule: every anchored edit's marker
sentence, every concept first line, and every chapter
scroll head must stand in the built phext exactly once."""
import pathlib

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p099')
T = D / 'texts'
flat = ' '.join((D / 'first-build.phext').read_text(encoding='utf-8').split())

def body(p): return p.read_text(encoding='utf-8').rstrip('\n')
def firstline(p): return ' '.join(body(p).split('\n')[0].split())

markers = [
    ('E1', '# World-model narrative — v111 (after Paper 097, 2026-11-25)'),
    ('E2', 'Hundred-and-fifteenth walk: the'),
    ('E3', "Paper 097 — C. Nastasescu and F. Van Oystaeyen, 'Graded and Filtered"),
    ('E4', "Paper 097 — C. Nastasescu and F. Van Oystaeyen (1979), 'Graded and Filtered"),
    ('E5', 'CLUSTERS (1073 canonical concepts after Paper 097)'),
    ('E6', 'Paper 097 extends the cluster (Chapter 115)'),
    ('E7', "Paper 097's machine (Chapter 115): the I-adic completion"),
    ('E8', '# 1.6.5 — The tally at Paper 097'),
    ('E9', "Paper 097's frontier (115.3.1): the book's own bibliography is not held"),
    ('E10', 'and so on to 115.3.1 — 114 of them'),
    ('E11a', '27. Paper 097 (Chapter 115) —'),
    ('E11b', 'Paper 098; questions stand open at Q442.'),
    ('E12', 'PAPER 097 — C. Nastasescu and F. Van Oystaeyen (two authors'),
    ('E13', 'THE COUNT: 495 named researchers and six companies — 465'),
    ('E14', '105 checks stand run'),
    ('E15', '092, 093, 094, 095, 096 and 097, Studies'),
    ('E16', "— and Paper 097's case (C. Nastasescu"),
    ('E17', 'Paper 097 draws no vectors and updates none. C. Nastasescu and F. Van Oystaeyen both enter'),
]
for n in range(1070, 1074):
    markers.append((f'c{n}', firstline(T / f'c{n}.txt')))
for name in ['ch115_11', 'ch115_12', 'ch115_13', 'ch115_14', 'ch115_15',
             'ch115_16', 'ch115_21', 'ch115_22', 'ch115_31']:
    markers.append((name, firstline(T / f'{name}.txt')))

bad = 0
for label, m in markers:
    c = flat.count(m)
    if c != 1: bad += 1
    print(f'{label}: {c} {"OK" if c == 1 else "FAIL"} | {m[:64]}')
print(f'\n{len(markers)} markers: {len(markers) - bad} verified, {bad} failures')
