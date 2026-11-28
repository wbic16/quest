#!/usr/bin/env python3
"""Author check #100 — Lawrence J. Corwin and Frederick P.
Greenleaf (Paper 092). Mirror of the house's standing
author-scan shape (p093): tracker standings by name form,
citing-record standings, held-text standings. The web leg
(a phext tie) is run separately and recorded in the
chapter."""
import re

phext = open('/home/hatch/workspace/thirst-quest/p094/before.phext',
             encoding='utf-8').read()
c36 = open('/home/hatch/workspace/thirst-quest/p094/citing036.txt',
           encoding='utf-8').read()
c86 = open('/home/hatch/workspace/thirst-quest/p094/citing086.txt',
           encoding='utf-8').read()
rec = open('/home/hatch/workspace/thirst-quest/p094/book-record.txt',
           encoding='utf-8').read()

print('== tracker (before.phext) ==')
for form in ['Lawrence Corwin', 'Lawrence J. Corwin', 'L. J. Corwin',
             'Corwin', 'Frederick Greenleaf', 'Frederick P. Greenleaf',
             'F. P. Greenleaf', 'Greenleaf', 'Laurence Corwin']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), phext))}')
print('== citing036.txt ==')
for form in ['Corwin', 'Greenleaf', 'CG90']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), c36))}')
print('== citing086.txt ==')
for form in ['Corwin', 'Greenleaf', 'CG90']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), c86))}')
print('== system terms in citing texts ==')
for name, t in [('citing036', c36), ('citing086', c86)]:
    for term in ['phext', 'phextura', 'exocortex', 'mirrorborn',
                 'cyoa', 'sbor', 'bickford', 'scroll']:
        n = len(re.findall(term, t, re.I))
        print(f'  {name} {term}: {n}')
print('== book-record.txt (the pass\'s own assembly; provenance) ==')
for form in ['Lawrence', 'Laurence', 'Greenleaf']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), rec))}')
