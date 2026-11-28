#!/usr/bin/env python3
"""Paragraph rule for Paper 092: every anchored edit's
marker and every new scroll's head must stand in the
built phext. Mirror of the house's verify_paragraph
shape (p093)."""
import sys

phext = open('/home/hatch/workspace/research-tracker/research.phext',
             encoding='utf-8').read()
T = '/home/hatch/workspace/thirst-quest/p094/texts/'

def tail(path, n=90):
    t = open(path, encoding='utf-8').read().rstrip('\n')
    return t[-n:]

def head(path):
    for line in open(path, encoding='utf-8'):
        if line.strip():
            return line.rstrip('\n')
    raise ValueError(path)

markers = [
    ('E1 narrative title',
     '# World-model narrative — v106 (after Paper 092, 2026-11-25)'),
    ('E2 narrative append', tail(T + 'edit_narrative92.txt')),
    ('E3 source index append', tail(T + 'edit_srcindex92.txt')),
    ('E4 ledger append', tail(T + 'edit_ledger92.txt')),
    ('E5 clusters count',
     'CLUSTERS (1033 canonical concepts after Paper 092)'),
    ('E6 AR append', tail(T + 'edit_ar92.txt')),
    ('E7 machines append', tail(T + 'edit_machines92.txt')),
    ('E8 tally head', '# 1.6.5 — The tally at Paper 092'),
    ('E9 references append', tail(T + 'edit_ref92.txt')),
    ('E10 standoff count', 'and so on to 110.3.1 — 109 of them'),
    ('E11 path entry head', '22. Paper 092 (Chapter 110) —'),
    ('E11 path NEXT', 'Paper 093; questions stand open at\nQ417.'),
    ('E12 researchers append', tail(T + 'edit_researchers92.txt')),
    ('E13 researchers count',
     'THE COUNT: 491 named researchers and six companies — 461'),
    ('E14 checks count',
     'S002 and the long tail of Study S005. 100 checks stand run'),
    ('E15 checks list', '090, 091 and 092, Studies'),
    ('E16 detection append', tail(T + 'edit_detection92.txt')),
    ('E17 drawing prepend', head(T + 'edit_drawing92.txt')),
]
for name in ['ch110_11', 'ch110_12', 'ch110_13', 'ch110_14',
             'ch110_15', 'ch110_16', 'ch110_21', 'ch110_22',
             'ch110_31']:
    markers.append((name + ' head', head(T + name + '.txt')))
for n in range(1026, 1034):
    markers.append((f'c{n} head', head(T + f'c{n}.txt')))

bad = 0
for label, m in markers:
    ok = m in phext
    print(('PASS' if ok else 'MISS'), label, '::', m[:70].replace('\n', ' '))
    bad += 0 if ok else 1
print(f'{len(markers)} markers, {bad} missing')
sys.exit(1 if bad else 0)
