#!/usr/bin/env python3
"""Paper 093 integration: Casselman (1989), Chapter 111.
Mirror of integrate_p094.py in shape; the tuple kinds
are read from the LIVE builder's Chapter 110 entries
(concepts ("scroll", ...); the chapter runs chapter /
scroll x5 / section / scroll / section) — NOT from
integrate_p094.py's own tuples, which are the
pre-repair forms leg 56's repairs corrected. Every
anchor asserted to occur exactly once before any edit
is applied; the builder's sha asserted before the
first edit."""
import hashlib, pathlib

B = pathlib.Path('/home/hatch/workspace/research-tracker/build_research_phext.py')
T95 = pathlib.Path('/home/hatch/workspace/thirst-quest/p095/texts')
T94 = pathlib.Path('/home/hatch/workspace/thirst-quest/p094/texts')
T93 = pathlib.Path('/home/hatch/workspace/thirst-quest/p093/texts')
EXPECTED_SHA = 'e1f1d7afd8ed1e58e59525a5d3c885e7b041eb5d37d333eee426b116eb765c87'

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
rep('# World-model narrative — v106 (after Paper 092, 2026-11-25)',
    '# World-model narrative — v107 (after Paper 093, 2026-11-25)', 'E1')
# E2 narrative append
a = body(T94 / 'edit_narrative92.txt')
rep(a, a + '\n\n' + body(T95 / 'edit_narrative93.txt'), 'E2')
# E3 source index append (run-on form, from the bytes)
a = body(T94 / 'edit_srcindex92.txt').lstrip('\n')
rep(a, a + body(T95 / 'edit_srcindex93.txt').lstrip('\n'), 'E3')
# E4 ledger append
a = body(T94 / 'edit_ledger92.txt')
rep(a, a + '\n' + body(T95 / 'edit_ledger93.txt'), 'E4')
# E5 clusters count
rep('CLUSTERS (1033 canonical concepts after Paper 092)',
    'CLUSTERS (1044 canonical concepts after Paper 093)', 'E5')
# E6 AR section append (run-on form)
a = body(T94 / 'edit_ar92.txt').lstrip('\n')
rep(a, a + body(T95 / 'edit_ar93.txt').lstrip('\n'), 'E6')
# E7 machines append
a = body(T94 / 'edit_machines92.txt')
rep(a, a + '\n\n' + body(T95 / 'edit_machines93.txt'), 'E7')
# E8 tally replacement
marker = '# 1.6.5 — The tally at Paper 092'
i = src.find(marker)
assert i >= 0, 'E8: tally marker missing'
j = src.find('"""', i)
assert j > i, 'E8: tally scroll end missing'
old = src[i:j]
assert 'first drawing of the new shape.' in old[-300:], \
    'E8: tally tail phrase not at the scroll tail'
src = src[:i] + body(T95 / 'edit_tally93.txt') + '\n' + src[j:]
print('ok E8')
# E9 references passage append
a = body(T94 / 'edit_ref92.txt')
rep(a, a + ' ' + body(T95 / 'edit_ref93.txt'), 'E9')
# E10 standoff count
rep('and so on to 110.3.1 — 109 of them',
    'and so on to 111.3.1 — 110 of them', 'E10')
# E11 path replacement: the standing NEXT block is
# Paper 092's form, read from the builder's bytes
a = ('\n\nNEXT: the next restructuring pass\n'
     'falls due at Paper 120 or 1040\n'
     'canonical concepts; the next paper is\n'
     'Paper 093; questions stand open at\n'
     'Q417.')
rep(a, '\n\n' + body(T95 / 'edit_path93.txt'), 'E11')
# E12 researchers append
a = body(T94 / 'edit_researchers92.txt')
rep(a, a + '\n\n' + body(T95 / 'edit_researchers93.txt'), 'E12')
# E13 researchers count line
rep('THE COUNT: 491 named researchers and six companies — 461\nacross the 92 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 491 named researchers and six companies — 461\nacross the 93 papers and Fringe F001; 38 named for the studies', 'E13')
# E14 checks count line
rep('S002 and the long tail of Study S005. 100 checks stand run',
    'S002 and the long tail of Study S005. 101 checks stand run', 'E14')
# E15 checks list
rep('089, 090, 091 and 092, Studies',
    '089, 090, 091, 092 and 093, Studies', 'E15')
# E16 detection passage append
a = body(T94 / 'edit_detection92.txt')
rep(a, a + '\n\n' + body(T95 / 'edit_detection93.txt'), 'E16')
# E17 novelty drawing prepend
a = body(T94 / 'edit_drawing92.txt') + '\n\n' + body(T93 / 'edit_drawing91.txt')
rep(a, body(T95 / 'edit_drawing93.txt') + '\n\n' + a, 'E17')

# concepts 1.2.1034-1.2.1044 before the Foundations
# marker, as ("scroll", ...) — the live kind, read from
# Chapter 110's concept entries in the builder
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1, 'concepts marker count'
block = ''
for n in range(1034, 1045):
    block += f'    ("scroll", """{body(T95 / f"c{n}.txt")}"""),\n'
src = src.replace(marker, block + marker)
print('ok concepts')

# chapter 111 at the SCROLLS tail, kinds from the live
# Chapter 110 entries: chapter / scroll x5 / section /
# scroll / section
tail_anchor = body(T94 / 'ch110_31.txt') + '"""),\n]'
assert src.count(tail_anchor) == 1, 'chapter tail anchor count'
kinds = ['chapter', 'scroll', 'scroll', 'scroll', 'scroll',
         'scroll', 'section', 'scroll', 'section']
names = ['ch111_11', 'ch111_12', 'ch111_13', 'ch111_14',
         'ch111_15', 'ch111_16', 'ch111_21', 'ch111_22',
         'ch111_31']
ch = ''
for kind, name in zip(kinds, names):
    ch += f'    ("{kind}", """{body(T95 / (name + ".txt"))}"""),\n'
src = src.replace(tail_anchor,
                  body(T94 / 'ch110_31.txt') + '"""),\n' + ch + ']')
print('ok chapter')

B.write_text(src, encoding='utf-8')
print('integrated; new builder sha256:',
      hashlib.sha256(B.read_bytes()).hexdigest())
