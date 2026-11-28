#!/usr/bin/env python3
"""Paper 100 integration: edit the tracker builder for Chapter 118.
Mirrors integrate_p101.py line for line. Every anchor asserted
exactly once; the builder's sha256 is verified before anything is
read from it (single-writer discipline). One departure from the
mirror, on the record: E11's anchor is read from the live builder's
bytes by span (head phrase to the NEXT block's tail), because
Restructuring Pass #51 inserted its own paragraph between Paper
099's path entry and the NEXT block after Paper 099's integration;
the span's head (entry 29 + the pass's paragraph) is preserved
byte-exact and only the NEXT block is superseded."""
import hashlib, pathlib, sys

RT = pathlib.Path('/home/hatch/workspace/research-tracker')
D = pathlib.Path('/home/hatch/workspace/thirst-quest/p102')
P101 = pathlib.Path('/home/hatch/workspace/thirst-quest/p101')
BUILDER = RT / 'build_research_phext.py'
OUT = D / 'builder_p102.py'
EXPECTED_SHA = 'e945940d0ed370188f9edbdf0df78e48521cdd799ccbb1318fc4f6aa78edd099'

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

# E1 — narrative: new head + Paper 100's walk paragraph appended
old_head = '# World-model narrative — v113 (after Paper 099, 2026-11-25)'
new_head = '# World-model narrative — v114 (after Paper 100, 2026-11-25)'
rep(old_head, new_head, 'E1a narrative head')
rep(body('edit_narrative99.txt', P101),
    body('edit_narrative99.txt', P101) + '\n' + body('edit_narrative100.txt'),
    'E1b narrative body')

# E2 — source index (1.1.2): entries concatenate directly; the
# anchor is the builder's tail form of Paper 099's line, without
# the file's leading newlines.
old = body('edit_srcindex99.txt', P101)[2:]
rep(old, old + body('edit_srcindex100.txt')[2:], 'E2 source index')

# E3 — paper ledger (1.1.4): entries separated by a single newline.
i = src.find('Paper 099 — A. Borel and J. Tits (1965)')
assert i > 0
old = body('edit_ledger99.txt', P101)
assert src.count(old) == 1
src = src.replace(old, old + '\n' + body('edit_ledger100.txt'), 1)
print('E3 paper ledger: ok')

# E4 — clusters header count
rep('CLUSTERS (1085 canonical concepts after Paper 099)',
    'CLUSTERS (1098 canonical concepts after Paper 100)', 'E4 clusters header')

# E5 — cluster AR scroll: paragraphs concatenate directly; the
# anchor is Paper 099's paragraph as it stands in the builder,
# extracted by its own head and tail phrases.
_a = src.find('Paper 099 extends the cluster')
_b = src.find('filed nineteenth.', _a)
assert _a > 0 and _b > _a
old = src[_a:_b + len('filed nineteenth.')]
assert old.startswith('Paper 099 extends the cluster (Chapter 117):')
rep(old, old + body('edit_ar100.txt'), 'E5 cluster AR')

# E6 — machines (1.3.x marker scroll): append Paper 100's machine.
old = body('edit_machines99.txt', P101).rstrip('\n')
rep(old, old + '\n\n' + body('edit_machines100.txt').rstrip('\n'), 'E6 machines')

# E7 — tally (1.6.5): whole-scroll replacement
old = body('edit_tally99.txt', P101)
rep(old, body('edit_tally100.txt'), 'E7 tally')

# E8 — tally tail phrase present in the new scroll
assert 'awaiting a first drawing of the new shape.' in body('edit_tally100.txt')[-300:]
print('E8 tally tail: ok')

# E9 — references master scroll: append Paper 100's frontier note
old = body('edit_ref99.txt', P101)
rep(old, old + body('edit_ref100.txt'), 'E9 references')

# E10 — standoff line: chapters now run to 118.3.1, 117 of them
rep('and so on to 117.3.1 — 116 of them',
    'and so on to 118.3.1 — 117 of them', 'E10 standoff')

# E11 — the path (1.5.5): span from Paper 099's entry through the
# NEXT block's tail, read from the live bytes (Pass #51's paragraph
# stands inside the span and is preserved byte-exact).
_a = src.find('29. Paper 099 (Chapter 117)')
_b = src.find('open at Q452.', _a)
assert _a > 0 and _b > _a
old = src[_a:_b + len('open at Q452.')]
assert src.count(old) == 1
_head, _sep, _next = old.partition('\n\nNEXT:')
assert _sep and _head.startswith('29. Paper 099 (Chapter 117)')
new = _head + '\n\n' + body('edit_path100.txt').rstrip('\n')
src = src.replace(old, new, 1)
print('E11 path: ok')

# E12 — researchers (1.5.6): append Paper 100's entry
old = body('edit_researchers99.txt', P101)
rep(old, old + '\n\n' + body('edit_researchers100.txt'), 'E12 researchers')

# E13 — researchers count line, on its own basis
rep('THE COUNT: 498 named researchers and six companies — 468\nacross the 99 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 498 named researchers and six companies — 468\nacross the 100 papers and Fringe F001; 38 named for the studies',
    'E13 researchers count')

# E15 — checks scroll: the count and the list tail
rep('107 checks stand run', '108 checks stand run', 'E15a checks count')
rep('097, 098 and 099, Studies S004,', '098, 099 and 100, Studies S004,', 'E15b checks list')

# E16 — detection cases (1.6.2): append Paper 100's case after Paper 099's
old = body('edit_detection99.txt', P101)
rep(old, old + body('edit_detection100.txt'), 'E16 detection cases')

# E17 — drawing scroll: the per-paper blocks run newest-first, so
# Paper 100's block is prepended ahead of Paper 099's.
old = body('edit_drawing99.txt', P101)
rep(old, body('edit_drawing100.txt') + '\n\n' + old, 'E17 drawing')

# E18 — concepts: insert 1.2.1086-1.2.1098 before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = ''.join(
    f'    ("scroll", """{body(n).rstrip(chr(10))}"""),\n'
    for n in ['c1086.txt', 'c1087.txt', 'c1088.txt', 'c1089.txt', 'c1090.txt',
              'c1091.txt', 'c1092.txt', 'c1093.txt', 'c1094.txt', 'c1095.txt',
              'c1096.txt', 'c1097.txt', 'c1098.txt'])
src = src.replace(marker, concepts + marker, 1)
print('E18 concepts: ok')

# E19 — chapter 118 tuples at the SCROLLS tail (the builder stores
# the bare text, trailing newline stripped — read from the bytes).
# The section tuples carry the synthesis / references TEXTS
# themselves — the section advance's text is the new section's
# first scroll (leg 62's owned item).
tail_anchor = body('ch117_31.txt', P101).rstrip('\n') + '"""),\n]'
assert src.count(tail_anchor) == 1, f'SCROLLS tail anchor occurs {src.count(tail_anchor)} times'
chapter = (
    '    ("chapter", """' + body('ch118_11.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch118_12.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch118_13.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch118_14.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch118_15.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch118_16.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch118_21.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch118_22.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch118_31.txt').rstrip('\n') + '"""),\n'
    ']'
)
src = src.replace(tail_anchor, body('ch117_31.txt', P101).rstrip('\n') + '"""),\n' + chapter, 1)
print('E19 chapter: ok')

OUT.write_text(src, encoding='utf-8')
print('builder written:', OUT, len(src), 'chars')
print('new builder sha256:', hashlib.sha256(src.encode()).hexdigest())
