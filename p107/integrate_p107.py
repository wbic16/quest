#!/usr/bin/env python3
"""Paper 102 integration: edit the tracker builder for Chapter 120.
Mirrors integrate_p106.py line for line. Every anchor asserted
exactly once; the builder's sha256 is verified before anything is
read from it (single-writer discipline). Departures from the mirror,
on the record: E5 appends to cluster AV (this paper's cluster);
no foundation is laid, so the mirror's E5b/E5c have no counterpart;
E12 draws eleven new researcher vectors (the mirror updated one in
place and drew none — its E12b has no counterpart); E11 keeps the
mirror's span method (head + Pass #52 block preserved byte-exact,
NEXT superseded)."""
import hashlib, pathlib

RT = pathlib.Path('/home/hatch/workspace/research-tracker')
D = pathlib.Path('/home/hatch/workspace/thirst-quest/p107')
P106 = pathlib.Path('/home/hatch/workspace/thirst-quest/p106')
BUILDER = RT / 'build_research_phext.py'
OUT = D / 'builder_p107.py'
EXPECTED_SHA = 'f3677f2434abec677025f05850981ee9f76e752344b44993e3b317a8fbb15770'

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_SHA, f'builder drift: {actual}'
src = BUILDER.read_text(encoding='utf-8')

def body(name, base=D):
    return (base / 'texts' / name).read_text(encoding='utf-8')

def rep(old, new, label):
    global src
    n = src.count(old)
    assert n == 1, f'{label}: anchor occurs {n} times'
    src = src.replace(old, new, 1)
    print(f'{label}: ok')

# E1 — narrative: new head + Paper 102's walk paragraph appended
rep('# World-model narrative — v115 (after Paper 101, 2026-11-25)',
    '# World-model narrative — v116 (after Paper 102, 2026-11-25)',
    'E1a narrative head')
rep(body('edit_narrative101.txt', P106),
    body('edit_narrative101.txt', P106) + '\n' + body('edit_narrative102.txt'),
    'E1b narrative body')

# E2 — source index: entries concatenate directly
old = body('edit_srcindex101.txt', P106)[2:]
rep(old, old + body('edit_srcindex102.txt')[2:], 'E2 source index')

# E3 — paper ledger: entries separated by a single newline
i = src.find('Paper 101 — Fei Pu (2025)')
assert i > 0
old = body('edit_ledger101.txt', P106)
assert src.count(old) == 1
src = src.replace(old, old + '\n' + body('edit_ledger102.txt'), 1)
print('E3 paper ledger: ok')

# E4 — clusters header count
rep('CLUSTERS (1106 canonical concepts after Paper 101)',
    'CLUSTERS (1119 canonical concepts after Paper 102)', 'E4 clusters header')

# E5 — cluster AV scroll: append Paper 102's extension paragraph at
# the AV scroll's tail (anchor: the Analog Bits paragraph's tail,
# read from the live bytes).
old = 'bibliography queued the paper.'
rep(old, old + body('edit_av102.txt'), 'E5 cluster AV')

# E6 — machines (1.5.2): append Paper 102's machines
old = body('edit_machines101.txt', P106).rstrip('\n')
rep(old, old + '\n\n' + body('edit_machines102.txt').rstrip('\n'), 'E6 machines')

# E7 — tally (1.6.5): whole-scroll replacement
old = body('edit_tally101.txt', P106)
rep(old, body('edit_tally102.txt'), 'E7 tally')

# E8 — tally tail phrase present in the new scroll
assert 'awaiting a first drawing of the new shape.' in body('edit_tally102.txt')[-300:]
print('E8 tally tail: ok')

# E9 — references master scroll: append Paper 102's frontier note
old = body('edit_ref101.txt', P106)
rep(old, old + body('edit_ref102.txt'), 'E9 references')

# E10 — standoff line: chapters now run to 120.3.1, 119 of them
rep('and so on to 119.3.1 — 118 of them',
    'and so on to 120.3.1 — 119 of them', 'E10 standoff')

# E11 — the path (1.5.5): span from Paper 101's entry through the
# NEXT block's tail; the span's head (entry 31 + the Pass #52
# block) is preserved byte-exact, entry 32 appended, NEXT superseded.
_a = src.find('31. Paper 101 (Chapter 119)')
_b = src.find('open at Q461.', _a)
assert _a > 0 and _b > _a
old = src[_a:_b + len('open at Q461.')]
assert src.count(old) == 1
_head, _sep, _next = old.partition('\n\nNEXT:')
assert _sep and _head.startswith('31. Paper 101 (Chapter 119)')
new = _head + '\n\n' + body('edit_path102.txt').rstrip('\n')
src = src.replace(old, new, 1)
print('E11 path: ok')

# E12 — researchers (1.5.6): append Paper 102's entry
old = body('edit_researchers101.txt', P106)
rep(old, old + '\n\n' + body('edit_researchers102.txt'), 'E12 researchers')

# E13 — researchers count line, on its own basis
rep('THE COUNT: 498 named researchers and six companies — 468\nacross the 101 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 509 named researchers and six companies — 479\nacross the 102 papers and Fringe F001; 38 named for the studies',
    'E13 researchers count')

# E15 — checks scroll: the count and the list tail
rep('109 checks stand run', '110 checks stand run', 'E15a checks count')
rep('099, 100 and 101, Studies S004,', '100, 101 and 102, Studies S004,', 'E15b checks list')

# E16 — detection cases (1.1.6): append Paper 102's case after Paper 101's
old = body('edit_detection101.txt', P106)
rep(old, old + body('edit_detection102.txt'), 'E16 detection cases')

# E17 — drawing scroll: per-paper blocks run newest-first; prepend
old = body('edit_drawing101.txt', P106)
rep(old, body('edit_drawing102.txt') + '\n\n' + old, 'E17 drawing')

# E18 — concepts: insert 1.2.1107-1.2.1119 before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = ''.join(
    f'    ("scroll", """{body(n).rstrip(chr(10))}"""),\n'
    for n in ['c1107.txt', 'c1108.txt', 'c1109.txt', 'c1110.txt',
              'c1111.txt', 'c1112.txt', 'c1113.txt', 'c1114.txt',
              'c1115.txt', 'c1116.txt', 'c1117.txt', 'c1118.txt',
              'c1119.txt'])
src = src.replace(marker, concepts + marker, 1)
print('E18 concepts: ok')

# E19 — chapter 120 tuples at the SCROLLS tail. The section tuples
# carry the synthesis / references TEXTS themselves (leg 62).
tail_anchor = body('ch119_31.txt', P106).rstrip('\n') + '"""),\n]'
assert src.count(tail_anchor) == 1, f'SCROLLS tail anchor occurs {src.count(tail_anchor)} times'
chapter = (
    '    ("chapter", """' + body('ch120_11.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch120_12.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch120_13.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch120_14.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch120_15.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch120_16.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch120_21.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch120_22.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch120_31.txt').rstrip('\n') + '"""),\n'
    ']'
)
src = src.replace(tail_anchor, body('ch119_31.txt', P106).rstrip('\n') + '"""),\n' + chapter, 1)
print('E19 chapter: ok')

OUT.write_text(src, encoding='utf-8')
print('builder written:', OUT, len(src), 'chars')
print('new builder sha256:', hashlib.sha256(src.encode()).hexdigest())
