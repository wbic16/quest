#!/usr/bin/env python3
"""Author check #99 — Nolan R. Wallach (Paper 091).
Mirror of the house's standing author-scan shape (p092):
tracker standings by name form, citing-record standings,
held-text standings. The web leg (a phext tie) is run
separately and recorded in the chapter."""
import re

phext = open('/home/hatch/workspace/thirst-quest/p093/before.phext',
             encoding='utf-8').read()
paper = open('/home/hatch/workspace/thirst-quest/p093/paper.txt',
             encoding='utf-8').read()
c36 = open('/home/hatch/workspace/thirst-quest/p093/citing036.txt',
           encoding='utf-8').read()
c82 = open('/home/hatch/workspace/thirst-quest/p093/citing082.txt',
           encoding='utf-8').read()

print('== tracker (before.phext) ==')
for form in ['Nolan Wallach', 'N. R. Wallach', 'Nolan R. Wallach',
             'Wallach']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), phext))}')
print('== paper.txt (the exposition) ==')
for form in ['NOLAN R. WALLACH', 'Nolan R. Wallach', 'Wallach']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), paper))}')
print('== citing036.txt ==')
for form in ['Wallach', 'Wal92']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), c36))}')
print('== citing082.txt ==')
for form in ['Wallach', 'Wa92']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), c82))}')
print('== tracker: phext-tie probes ==')
for form in ['phext.io', 'docs.phext', 'phext-lattice', 'wbic16']:
    print(f'  {form!r}: {len(re.findall(re.escape(form), phext))}')
