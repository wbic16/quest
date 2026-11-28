#!/usr/bin/env python3
"""Paper 097 integration: Nastasescu & Van Oystaeyen
(1979), Chapter 115. Mirror of integrate_p098.py in
shape; the tuple kinds are read from the LIVE builder's
Chapter 114 entries (concepts ("scroll", ...); the
chapter runs chapter / scroll x5 / section / scroll /
section) — NOT from integrate_p098.py's own tuples.
Every anchor asserted to occur exactly once before any
edit is applied; the builder's sha asserted before the
first edit."""
import hashlib, pathlib

B = pathlib.Path('/home/hatch/workspace/research-tracker/build_research_phext.py')
T99 = pathlib.Path('/home/hatch/workspace/thirst-quest/p099/texts')
T98 = pathlib.Path('/home/hatch/workspace/thirst-quest/p098/texts')
T97 = pathlib.Path('/home/hatch/workspace/thirst-quest/p097/texts')
EXPECTED_SHA = '427f128dc408dc538ad723de19f6e59dc9ff145ef55d185dd42959f1dffa3cc8'

src = B.read_text(encoding='utf-8')
actual = hashlib.sha256(B.read_bytes()).hexdigest()
assert actual == EXPECTED_SHA, f'builder sha drift: {actual}'
print('builder sha verified:', actual[:16])

def body(p):
    return p.read_text(encoding='utf-8').rstrip('\n')

def rep(old, new, label):
    global src
    n = src.count(old)
    assert n == 1, f'{label}: anchor occurs {n} times'
    src = src.replace(old, new)
    print('ok', label)

# E1 narrative title
rep('# World-model narrative — v110 (after Paper 096, 2026-11-25)',
    '# World-model narrative — v111 (after Paper 097, 2026-11-25)', 'E1')
# E2 narrative append
a = body(T98 / 'edit_narrative96.txt')
rep(a, a + '\n\n' + body(T99 / 'edit_narrative97.txt'), 'E2')
# E3 source index append (run-on form, from the bytes)
a = body(T98 / 'edit_srcindex96.txt').lstrip('\n')
rep(a, a + body(T99 / 'edit_srcindex97.txt').lstrip('\n'), 'E3')
# E4 ledger append
a = body(T98 / 'edit_ledger96.txt')
rep(a, a + '\n' + body(T99 / 'edit_ledger97.txt'), 'E4')
# E5 clusters count
rep('CLUSTERS (1069 canonical concepts after Paper 096)',
    'CLUSTERS (1073 canonical concepts after Paper 097)', 'E5')
# E6 AR section append (run-on form)
a = body(T98 / 'edit_ar96.txt').lstrip('\n')
rep(a, a + body(T99 / 'edit_ar97.txt').lstrip('\n'), 'E6')
# E7 machines append
a = body(T98 / 'edit_machines96.txt')
rep(a, a + '\n\n' + body(T99 / 'edit_machines97.txt'), 'E7')
# E8 tally replacement
marker = '# 1.6.5 — The tally at Paper 096'
i = src.find(marker)
assert i >= 0, 'E8: tally marker missing'
j = src.find('"""', i)
assert j > i, 'E8: tally scroll end missing'
old = src[i:j]
assert 'awaiting a first\ndrawing of the new shape.' in old[-300:], \
    'E8: tally tail phrase not at the scroll tail'
src = src[:i] + body(T99 / 'edit_tally97.txt') + '\n' + src[j:]
print('ok E8')
# E9 references passage append
a = body(T98 / 'edit_ref96.txt')
rep(a, a + ' ' + body(T99 / 'edit_ref97.txt'), 'E9')
# E10 standoff count
rep('and so on to 114.3.1 — 113 of them',
    'and so on to 115.3.1 — 114 of them', 'E10')
# E11 path replacement: the standing NEXT block is
# Pass #50's form, read from the builder's bytes
a = ('\n\nNEXT: the next restructuring\n'
     'pass (Pass #51) falls due at\n'
     'Paper 130 or 1,080 canonical\n'
     'concepts; the next paper is\n'
     'Paper 097; questions stand\n'
     'open at Q437.')
rep(a, '\n\n' + body(T99 / 'edit_path97.txt'), 'E11')
# E12 researchers append
a = body(T98 / 'edit_researchers96.txt')
rep(a, a + '\n\n' + body(T99 / 'edit_researchers97.txt'), 'E12')
# E13 researchers count line
rep('THE COUNT: 493 named researchers and six companies — 463\nacross the 96 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 495 named researchers and six companies — 465\nacross the 97 papers and Fringe F001; 38 named for the studies', 'E13')
# E14 checks count line
rep('S002 and the long tail of Study S005. 104 checks stand run',
    'S002 and the long tail of Study S005. 105 checks stand run', 'E14')
# E15 checks list
rep('092, 093, 094, 095 and 096, Studies',
    '092, 093, 094, 095, 096 and 097, Studies', 'E15')
# E16 detection passage append
a = body(T98 / 'edit_detection96.txt')
rep(a, a + '\n\n' + body(T99 / 'edit_detection97.txt'), 'E16')
# E17 novelty drawing prepend
a = body(T98 / 'edit_drawing96.txt') + '\n\n' + body(T97 / 'edit_drawing95.txt')
rep(a, body(T99 / 'edit_drawing97.txt') + '\n\n' + a, 'E17')

# concepts 1.2.1070-1.2.1073 before the Foundations
# marker, as ("scroll", ...) — the live kind, read from
# Chapter 114's concept entries in the builder
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1, 'concepts marker count'
block = ''
for n in range(1070, 1074):
    block += f'    ("scroll", """{body(T99 / f"c{n}.txt")}"""),\n'
src = src.replace(marker, block + marker)
print('ok concepts')

# chapter 115 at the SCROLLS tail, kinds from the live
# Chapter 114 entries: chapter / scroll x5 / section /
# scroll / section
tail_anchor = body(T98 / 'ch114_31.txt') + '"""),\n]'
assert src.count(tail_anchor) == 1, 'chapter tail anchor count'
kinds = ['chapter', 'scroll', 'scroll', 'scroll', 'scroll',
         'scroll', 'section', 'scroll', 'section']
names = ['ch115_11', 'ch115_12', 'ch115_13', 'ch115_14',
         'ch115_15', 'ch115_16', 'ch115_21', 'ch115_22',
         'ch115_31']
ch = ''
for kind, name in zip(kinds, names):
    ch += f'    ("{kind}", """{body(T99 / (name + ".txt"))}"""),\n'
src = src.replace(tail_anchor,
                  body(T98 / 'ch114_31.txt') + '"""),\n' + ch + ']')
print('ok chapter')

B.write_text(src, encoding='utf-8')
print('integrated; new builder sha256:',
      hashlib.sha256(B.read_bytes()).hexdigest())
