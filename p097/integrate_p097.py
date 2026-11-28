#!/usr/bin/env python3
"""Paper 095 integration: Hecht & Schmid (1983), Chapter 113.
Mirror of integrate_p096.py in shape; the tuple kinds
are read from the LIVE builder's Chapter 112 entries
(concepts ("scroll", ...); the chapter runs chapter /
scroll x5 / section / scroll / section) — NOT from
integrate_p096.py's own tuples. Every anchor asserted
to occur exactly once before any edit is applied; the
builder's sha asserted before the first edit."""
import hashlib, pathlib

B = pathlib.Path('/home/hatch/workspace/research-tracker/build_research_phext.py')
T97 = pathlib.Path('/home/hatch/workspace/thirst-quest/p097/texts')
T96 = pathlib.Path('/home/hatch/workspace/thirst-quest/p096/texts')
T95 = pathlib.Path('/home/hatch/workspace/thirst-quest/p095/texts')
EXPECTED_SHA = '300fa5df0fab01594178c6af7696d5340a6f62c57e5842f61e01162239774c98'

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
rep('# World-model narrative — v108 (after Paper 094, 2026-11-25)',
    '# World-model narrative — v109 (after Paper 095, 2026-11-25)', 'E1')
# E2 narrative append
a = body(T96 / 'edit_narrative94.txt')
rep(a, a + '\n\n' + body(T97 / 'edit_narrative95.txt'), 'E2')
# E3 source index append (run-on form, from the bytes)
a = body(T96 / 'edit_srcindex94.txt').lstrip('\n')
rep(a, a + body(T97 / 'edit_srcindex95.txt').lstrip('\n'), 'E3')
# E4 ledger append
a = body(T96 / 'edit_ledger94.txt')
rep(a, a + '\n' + body(T97 / 'edit_ledger95.txt'), 'E4')
# E5 clusters count
rep('CLUSTERS (1054 canonical concepts after Paper 094)',
    'CLUSTERS (1064 canonical concepts after Paper 095)', 'E5')
# E6 AR section append (run-on form)
a = body(T96 / 'edit_ar94.txt').lstrip('\n')
rep(a, a + body(T97 / 'edit_ar95.txt').lstrip('\n'), 'E6')
# E7 machines append
a = body(T96 / 'edit_machines94.txt')
rep(a, a + '\n\n' + body(T97 / 'edit_machines95.txt'), 'E7')
# E8 tally replacement
marker = '# 1.6.5 — The tally at Paper 094'
i = src.find(marker)
assert i >= 0, 'E8: tally marker missing'
j = src.find('"""', i)
assert j > i, 'E8: tally scroll end missing'
old = src[i:j]
assert 'first drawing of the new shape.' in old[-300:], \
    'E8: tally tail phrase not at the scroll tail'
src = src[:i] + body(T97 / 'edit_tally95.txt') + '\n' + src[j:]
print('ok E8')
# E9 references passage append
a = body(T96 / 'edit_ref94.txt')
rep(a, a + ' ' + body(T97 / 'edit_ref95.txt'), 'E9')
# E10 standoff count
rep('and so on to 112.3.1 — 111 of them',
    'and so on to 113.3.1 — 112 of them', 'E10')
# E11 path replacement: the standing NEXT block is
# Paper 094's form, read from the builder's bytes
a = ('\n\nNEXT: the next restructuring pass\n'
     'falls due at Paper 125 or 1060\n'
     'canonical concepts; the next paper is\n'
     'Paper 095; questions stand open at\n'
     'Q427.')
rep(a, '\n\n' + body(T97 / 'edit_path95.txt'), 'E11')
# E12 researchers append
a = body(T96 / 'edit_researchers94.txt')
rep(a, a + '\n\n' + body(T97 / 'edit_researchers95.txt'), 'E12')
# E13 researchers count line
rep('THE COUNT: 491 named researchers and six companies — 461\nacross the 94 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 492 named researchers and six companies — 462\nacross the 95 papers and Fringe F001; 38 named for the studies', 'E13')
# E14 checks count line
rep('S002 and the long tail of Study S005. 102 checks stand run',
    'S002 and the long tail of Study S005. 103 checks stand run', 'E14')
# E15 checks list
rep('089, 090, 091, 092, 093 and 094, Studies',
    '089, 090, 091, 092, 093, 094 and 095, Studies', 'E15')
# E16 detection passage append
a = body(T96 / 'edit_detection94.txt')
rep(a, a + '\n\n' + body(T97 / 'edit_detection95.txt'), 'E16')
# E17 novelty drawing prepend
a = body(T96 / 'edit_drawing94.txt') + '\n\n' + body(T95 / 'edit_drawing93.txt')
rep(a, body(T97 / 'edit_drawing95.txt') + '\n\n' + a, 'E17')

# concepts 1.2.1055-1.2.1064 before the Foundations
# marker, as ("scroll", ...) — the live kind, read from
# Chapter 112's concept entries in the builder
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1, 'concepts marker count'
block = ''
for n in range(1055, 1065):
    block += f'    ("scroll", """{body(T97 / f"c{n}.txt")}"""),\n'
src = src.replace(marker, block + marker)
print('ok concepts')

# chapter 113 at the SCROLLS tail, kinds from the live
# Chapter 112 entries: chapter / scroll x5 / section /
# scroll / section
tail_anchor = body(T96 / 'ch112_31.txt') + '"""),\n]'
assert src.count(tail_anchor) == 1, 'chapter tail anchor count'
kinds = ['chapter', 'scroll', 'scroll', 'scroll', 'scroll',
         'scroll', 'section', 'scroll', 'section']
names = ['ch113_11', 'ch113_12', 'ch113_13', 'ch113_14',
         'ch113_15', 'ch113_16', 'ch113_21', 'ch113_22',
         'ch113_31']
ch = ''
for kind, name in zip(kinds, names):
    ch += f'    ("{kind}", """{body(T97 / (name + ".txt"))}"""),\n'
src = src.replace(tail_anchor,
                  body(T96 / 'ch112_31.txt') + '"""),\n' + ch + ']')
print('ok chapter')

B.write_text(src, encoding='utf-8')
print('integrated; new builder sha256:',
      hashlib.sha256(B.read_bytes()).hexdigest())
