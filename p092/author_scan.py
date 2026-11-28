#!/usr/bin/env python3
"""Author check #98 legs 1-3 for Paper 090 (Hecht & Taylor 1998),
mirroring verify_hand.py's author_scan legs: surname and
full-name standings in the tracker before this filing, and in
the citing records. Leg 4 (the local archive) is run by hand
and recorded in the hand-check output."""
import re
import sys

raw = open('/home/hatch/workspace/thirst-quest/p092/before.phext', 'rb').read().decode('utf-8')
c36 = open('/home/hatch/workspace/thirst-quest/p092/citing036.txt').read()
c84 = open('/home/hatch/workspace/thirst-quest/p092/citing084.txt').read()

fails = []


def chk(label, cond, detail=''):
    print(('PASS ' if cond else 'FAIL ') + label + (f' — {detail}' if detail else ''))
    if not cond:
        fails.append(label)


for surname in ['Hecht', 'Taylor']:
    n = len(re.findall(surname, raw))
    print(f'tracker surname {surname}: {n}')
for full in ['Henryk Hecht', 'Joseph Taylor', 'Joseph L. Taylor', 'J. L. Taylor']:
    n = len(re.findall(re.escape(full), raw))
    print(f'tracker full name {full!r}: {n}')
for label, txt in [('citing036', c36), ('citing084', c84)]:
    for surname in ['Hecht', 'Taylor']:
        n = len(re.findall(surname, txt))
        print(f'{label} surname {surname}: {n}')

# the roster scroll 1.1.4 carries the researcher standings
i = raw.find('488 named researchers')
print('roster anchor 488 named researchers:', 'found' if i >= 0 else 'MISSING')
if i >= 0:
    seg = raw[i:i + 200]
    print('roster segment:', seg.replace('\n', ' | ')[:200])

print()
print('AUTHOR SCAN DONE' if not fails else f'AUTHOR SCAN FAILURES: {fails}')
sys.exit(1 if fails else 0)
