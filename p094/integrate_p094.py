#!/usr/bin/env python3
"""Paper 092 integration: Corwin & Greenleaf (1990),
Chapter 110. Mirror of integrate_p093.py, line for line
in shape; every anchor asserted to occur exactly once
before any edit is applied; the builder's sha asserted
before the first edit."""
import hashlib, pathlib, sys

B = pathlib.Path('/home/hatch/workspace/research-tracker/build_research_phext.py')
T94 = pathlib.Path('/home/hatch/workspace/thirst-quest/p094/texts')
T93 = pathlib.Path('/home/hatch/workspace/thirst-quest/p093/texts')
T92 = pathlib.Path('/home/hatch/workspace/thirst-quest/p092/texts')
EXPECTED_SHA = '002aed1c7b4f0e6fa78e94efa8d9a013600882431a8d632f06060f90b635bfdc'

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
rep('# World-model narrative — v105 (after Paper 091, 2026-11-25)',
    '# World-model narrative — v106 (after Paper 092, 2026-11-25)', 'E1')
# E2 narrative append
a = body(T93 / 'edit_narrative91.txt')
rep(a, a + '\n\n' + body(T94 / 'edit_narrative92.txt'), 'E2')
# E3 source index append (the standing bytes carry the
# entry without its file's leading newline — run-on
# after the predecessor entry; anchor and append in
# that form, from the bytes)
a = body(T93 / 'edit_srcindex91.txt').lstrip('\n')
rep(a, a + body(T94 / 'edit_srcindex92.txt').lstrip('\n'), 'E3')
# E4 ledger append
a = body(T93 / 'edit_ledger91.txt')
rep(a, a + '\n' + body(T94 / 'edit_ledger92.txt'), 'E4')
# E5 clusters count
rep('CLUSTERS (1025 canonical concepts after Paper 091)',
    'CLUSTERS (1033 canonical concepts after Paper 092)', 'E5')
# E6 AR section append (same standing form as E3:
# the entry stands in the builder without its file's
# leading newline)
a = body(T93 / 'edit_ar91.txt').lstrip('\n')
rep(a, a + body(T94 / 'edit_ar92.txt').lstrip('\n'), 'E6')
# E7 machines append
a = body(T93 / 'edit_machines91.txt')
rep(a, a + '\n\n' + body(T94 / 'edit_machines92.txt'), 'E7')
# E8 tally replacement (span from the standing tally head
# to the end of its scroll literal; the tail phrase is
# asserted from the bytes as they stand)
marker = '# 1.6.5 — The tally at Paper 091'
i = src.find(marker)
assert i >= 0, 'E8: tally marker missing'
j = src.find('"""', i)
assert j > i, 'E8: tally scroll end missing'
old = src[i:j]
assert 'first drawing of the new shape.' in old[-300:], \
    'E8: tally tail phrase not at the scroll tail'
src = src[:i] + body(T94 / 'edit_tally92.txt') + '\n' + src[j:]
print('ok E8')
# E9 references passage append
a = body(T93 / 'edit_ref91.txt')
rep(a, a + ' ' + body(T94 / 'edit_ref92.txt'), 'E9')
# E10 standoff count
rep('and so on to 109.3.1 — 108 of them',
    'and so on to 110.3.1 — 109 of them', 'E10')
# E11 path replacement: the standing NEXT block is
# Pass #48's form, read from the builder's bytes
# (Pass #48 re-pointed it after Paper 091's filing);
# the new entry is appended before it in the scroll's
# wrapped, numbered form
a = ('\n\nNEXT: the next restructuring pass\n'
     'falls due at Paper 120 or 1040\n'
     'canonical concepts; the next paper is\n'
     'Paper 092; questions stand open at\n'
     'Q412.')
rep(a, '\n\n' + body(T94 / 'edit_path92.txt'), 'E11')
# E12 researchers append
a = body(T93 / 'edit_researchers91.txt')
rep(a, a + '\n\n' + body(T94 / 'edit_researchers92.txt'), 'E12')
# E13 researchers count line
rep('THE COUNT: 489 named researchers and six companies — 459\nacross the 91 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 491 named researchers and six companies — 461\nacross the 92 papers and Fringe F001; 38 named for the studies', 'E13')
# E14 checks count line
rep('S002 and the long tail of Study S005. 99 checks stand run',
    'S002 and the long tail of Study S005. 100 checks stand run', 'E14')
# E15 checks list
rep('073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087, 088, 089, 090 and 091, Studies',
    '073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087, 088, 089, 090, 091 and 092, Studies', 'E15')
# E16 detection passage append
a = body(T93 / 'edit_detection91.txt')
rep(a, a + '\n\n' + body(T94 / 'edit_detection92.txt'), 'E16')
# E17 novelty drawing prepend
a = body(T93 / 'edit_drawing91.txt') + '\n\n' + body(T92 / 'edit_drawing90.txt')
rep(a, body(T94 / 'edit_drawing92.txt') + '\n\n' + a, 'E17')

# concepts 1.2.1026-1.2.1033 before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1, 'concepts marker count'
block = ''
for n in range(1026, 1034):
    block += f'    ("section", """{body(T94 / f"c{n}.txt")}"""),\n'
src = src.replace(marker, block + marker)
print('ok concepts')

# chapter 110 at the SCROLLS tail (the standing tail
# closes the predecessor's literal directly — no
# newline before the closing quotes, from the bytes)
tail_anchor = body(T93 / 'ch109_31.txt') + '"""),\n]'
assert src.count(tail_anchor) == 1, 'chapter tail anchor count'
ch = ''
for name in ['ch110_11', 'ch110_12', 'ch110_13', 'ch110_14',
             'ch110_15', 'ch110_16', 'ch110_21', 'ch110_22',
             'ch110_31']:
    ch += f'    ("chapter", """{body(T94 / (name + ".txt"))}"""),\n'
src = src.replace(tail_anchor,
                  body(T93 / 'ch109_31.txt') + '"""),\n' + ch + ']')
print('ok chapter')

B.write_text(src, encoding='utf-8')
print('integrated; new builder sha256:',
      hashlib.sha256(B.read_bytes()).hexdigest())
