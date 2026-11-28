#!/usr/bin/env python3
"""Repair: the integration inserted Paper 092's concepts
as ("section", ...) tuples; the standing kind for
concept entries is ("scroll", ...) (verified on the
bytes at concept 1.2.1025's entry). Remove the eight
section tuples and re-insert the same texts as scroll
tuples before the Foundations marker. Builder sha
asserted at entry (the integrate's output)."""
import hashlib, pathlib

B = pathlib.Path('/home/hatch/workspace/research-tracker/build_research_phext.py')
T94 = pathlib.Path('/home/hatch/workspace/thirst-quest/p094/texts')
EXPECTED = 'ed25388436050d4df20c3c907b7329940853c47cdf43b9da2d20ec0a8fc715e1'

actual = hashlib.sha256(B.read_bytes()).hexdigest()
assert actual == EXPECTED, f'builder sha drift: {actual}'
src = B.read_text(encoding='utf-8')

def body(p):
    return p.read_text(encoding='utf-8').rstrip('\n')

old_block = ''
new_block = ''
for n in range(1026, 1034):
    old_block += f'    ("section", """{body(T94 / f"c{n}.txt")}"""),\n'
    new_block += f'    ("scroll", """{body(T94 / f"c{n}.txt")}"""),\n'
assert src.count(old_block) == 1, f'old block count {src.count(old_block)}'
src = src.replace(old_block, new_block)
print('concept tuples re-kinded: section -> scroll (8)')

B.write_text(src, encoding='utf-8')
print('new builder sha256:',
      hashlib.sha256(B.read_bytes()).hexdigest())
