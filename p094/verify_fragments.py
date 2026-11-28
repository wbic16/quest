#!/usr/bin/env python3
"""Verify every `present` fragment in p094.check against the
held bytes locally, before the harness run (the P093 lesson:
fragments drawn from a wrapped display fail; fragments drawn
from the bytes stand)."""
import pathlib, sys

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p094')
texts = {}
bad = 0
for line in (D / 'p094.check').read_text(encoding='utf-8').splitlines():
    parts = line.split(' ', 2)
    if len(parts) == 3 and parts[0] == 'present':
        fname, frag = parts[1], parts[2]
        if fname not in texts:
            texts[fname] = (D / fname).read_text(encoding='utf-8')
        ok = frag in texts[fname]
        print(('PASS' if ok else 'MISS'), fname, '::', frag[:60])
        bad += 0 if ok else 1
print('fragments bad:', bad)
sys.exit(1 if bad else 0)
