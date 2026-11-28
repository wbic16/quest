#!/usr/bin/env python3
"""Author check #101 — William Casselman (Paper 093).
Mirror of the house's standing author-scan shape (p094):
tracker standings by name form, citing-record standings,
held-text standings. The web leg (a phext tie) is run
separately and recorded in the chapter. Casselman already
stands as a researcher from Paper 089 (CHM00's first
author); the check runs entire regardless."""
import re

phext = open('/home/hatch/workspace/thirst-quest/p095/before.phext',
             encoding='utf-8').read()
c36 = open('/home/hatch/workspace/thirst-quest/p095/citing036.txt',
           encoding='utf-8').read()
c86 = open('/home/hatch/workspace/thirst-quest/p095/citing086.txt',
           encoding='utf-8').read()
pap = open('/home/hatch/workspace/thirst-quest/p095/paper.txt',
           encoding='utf-8').read()

print('== tracker (before.phext) ==')
for form in ['William Casselman', 'W. Casselman', 'Bill Casselman',
             'Casselman']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), phext))}')
print('== citing036.txt ==')
for form in ['Casselman', 'Cas89']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), c36))}')
print('== citing086.txt ==')
for form in ['Casselman', 'Cas89']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), c86))}')
print('== paper.txt (the work itself) ==')
for form in ['Casselman', 'Wallach', 'Osborne', 'Kashiwara']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), pap))}')
print('== system terms in the held texts ==')
for name, t in [('paper', pap), ('citing036', c36), ('citing086', c86)]:
    for term in ['phext', 'phextura', 'exocortex', 'mirrorborn',
                 'cyoa', 'sbor', 'bickford']:
        n = len(re.findall(term, t, re.I))
        print(f'  {name} {term}: {n}')
