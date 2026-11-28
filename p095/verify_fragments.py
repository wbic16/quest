#!/usr/bin/env python3
"""Fragment verifier for Paper 093: every `present`
declaration in p095.check must quote its held file's
exact bytes (single line, no wrap-crossing). Run BEFORE
the harness. Mirror of the house's fragment discipline
(p094)."""
import pathlib, sys

P95 = pathlib.Path('/home/hatch/workspace/thirst-quest/p095')
files = {n: (P95 / n).read_text(encoding='utf-8')
         for n in ('paper.txt', 'citing036.txt', 'citing086.txt')}
bad = 0
for line in (P95 / 'p095.check').read_text(encoding='utf-8').splitlines():
    parts = line.split(' ', 2)
    if len(parts) == 3 and parts[0] == 'present':
        _, fname, frag = parts
        ok = frag in files[fname]
        print(('PASS' if ok else 'MISS'), fname, '::', frag[:70])
        bad += 0 if ok else 1
print('fragments bad:', bad)
sys.exit(1 if bad else 0)
