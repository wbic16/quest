#!/usr/bin/env python3
"""Repair 2: the integration inserted Paper 092's
chapter scrolls all as ("chapter", ...) tuples; the
standing kinds, read from Chapter 109's entries in the
builder's bytes, are chapter / scroll x5 / section /
scroll / section. Re-kind the eight follower tuples.
Builder sha asserted at entry (repair 1's output)."""
import hashlib, pathlib

B = pathlib.Path('/home/hatch/workspace/research-tracker/build_research_phext.py')
T94 = pathlib.Path('/home/hatch/workspace/thirst-quest/p094/texts')
EXPECTED = '2a6468d20b4de0c8bb5d620fd124a208c25896ee79536f95b709df0afd1bb2cb'

actual = hashlib.sha256(B.read_bytes()).hexdigest()
assert actual == EXPECTED, f'builder sha drift: {actual}'
src = B.read_text(encoding='utf-8')

def body(p):
    return p.read_text(encoding='utf-8').rstrip('\n')

kinds = [('ch110_12', 'scroll'), ('ch110_13', 'scroll'),
         ('ch110_14', 'scroll'), ('ch110_15', 'scroll'),
         ('ch110_16', 'scroll'), ('ch110_21', 'section'),
         ('ch110_22', 'scroll'), ('ch110_31', 'section')]
for name, kind in kinds:
    old = f'    ("chapter", """{body(T94 / (name + ".txt"))}"""),'
    new = f'    ("{kind}", """{body(T94 / (name + ".txt"))}"""),'
    n = src.count(old)
    assert n == 1, f'{name}: occurs {n} times'
    src = src.replace(old, new)
    print('ok', name, '->', kind)

B.write_text(src, encoding='utf-8')
print('new builder sha256:',
      hashlib.sha256(B.read_bytes()).hexdigest())
