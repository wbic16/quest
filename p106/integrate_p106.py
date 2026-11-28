#!/usr/bin/env python3
"""Paper 101 integration: edit the tracker builder for Chapter 119.
Mirrors integrate_p102.py line for line. Every anchor asserted
exactly once; the builder's sha256 is verified before anything is
read from it (single-writer discipline). Departures from the mirror,
on the record: E5 appends to cluster AQ (this paper's cluster), not
AR; E5b/E5c lay the foundation (scroll + ledger line) — Paper 100
laid none, so the mirror has no form for it; the anchors are read
from the live builder's bytes. E11 keeps the mirror's span method
(head + Pass #51-era form preserved byte-exact, NEXT superseded).
E12b updates Fei Pu's drawn novelty line in place inside his
Paper 035 researchers entry — the one precedent is Paper 100's
in-place update; the anchor carries the entry's own following
words ('no work of hers') so the identically-shaped line in Le
Chen's entry cannot match."""
import hashlib, pathlib, sys

RT = pathlib.Path('/home/hatch/workspace/research-tracker')
D = pathlib.Path('/home/hatch/workspace/thirst-quest/p106')
P102 = pathlib.Path('/home/hatch/workspace/thirst-quest/p102')
BUILDER = RT / 'build_research_phext.py'
OUT = D / 'builder_p106.py'
EXPECTED_SHA = '0c9eebdd3e0e2d7c1c6019d8e618f4976710798f94fa1f6c0e8d851cb15f6270'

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

# E1 — narrative: new head + Paper 101's walk paragraph appended
old_head = '# World-model narrative — v114 (after Paper 100, 2026-11-25)'
new_head = '# World-model narrative — v115 (after Paper 101, 2026-11-25)'
rep(old_head, new_head, 'E1a narrative head')
rep(body('edit_narrative100.txt', P102),
    body('edit_narrative100.txt', P102) + '\n' + body('edit_narrative101.txt'),
    'E1b narrative body')

# E2 — source index (1.1.2): entries concatenate directly; the
# anchor is the builder's tail form of Paper 100's line, without
# the file's leading newlines.
old = body('edit_srcindex100.txt', P102)[2:]
rep(old, old + body('edit_srcindex101.txt')[2:], 'E2 source index')

# E3 — paper ledger (1.1.4): entries separated by a single newline.
i = src.find('Paper 100 — Kaidi Wu and Jun Yu (2026)')
assert i > 0
old = body('edit_ledger100.txt', P102)
assert src.count(old) == 1
src = src.replace(old, old + '\n' + body('edit_ledger101.txt'), 1)
print('E3 paper ledger: ok')

# E4 — clusters header count
rep('CLUSTERS (1098 canonical concepts after Paper 100)',
    'CLUSTERS (1106 canonical concepts after Paper 101)', 'E4 clusters header')

# E5 — cluster AQ scroll: paragraphs concatenate directly (the
# house form, verified at the AR junctions on the built bytes);
# the anchor is the AQ paragraph's tail at its paragraph break.
old = 'defined word 1.3.355.\n\nCLUSTER AR'
rep(old, 'defined word 1.3.355.' + body('edit_aq101.txt') + '\n\nCLUSTER AR',
    'E5 cluster AQ')

# E5b — foundation scroll 1.3.382, inserted after the bit's scroll
# tuple (7-space indent, the foundations section's own form).
old = 'threshold reads them cleanly."""),'
rep(old, old + '\n       ("scroll", """' + body('f1382.txt').rstrip('\n') + '"""),',
    'E5b foundation scroll')

# E5c — foundations ledger scroll: append the Paper 101 line.
old = 'foundation 1.3.381 — the bit.\n"""),'
rep(old, 'foundation 1.3.381 — the bit.\nAdded with Paper 101 (2026-11-25):\nfoundation 1.3.382 — association.\n"""),',
    'E5c foundations ledger')

# E6 — machines (1.3.x marker scroll): append Paper 101's machine.
old = body('edit_machines100.txt', P102).rstrip('\n')
rep(old, old + '\n\n' + body('edit_machines101.txt').rstrip('\n'), 'E6 machines')

# E7 — tally (1.6.5): whole-scroll replacement
old = body('edit_tally100.txt', P102)
rep(old, body('edit_tally101.txt'), 'E7 tally')

# E8 — tally tail phrase present in the new scroll
assert 'awaiting a first drawing of the new shape.' in body('edit_tally101.txt')[-300:]
print('E8 tally tail: ok')

# E9 — references master scroll: append Paper 101's frontier note
old = body('edit_ref100.txt', P102)
rep(old, old + body('edit_ref101.txt'), 'E9 references')

# E10 — standoff line: chapters now run to 119.3.1, 118 of them
rep('and so on to 118.3.1 — 117 of them',
    'and so on to 119.3.1 — 118 of them', 'E10 standoff')

# E11 — the path (1.5.5): span from Paper 100's entry through the
# NEXT block's tail, read from the live bytes (the span's head —
# entry 30 with its standing form — is preserved byte-exact).
_a = src.find('30. Paper 100 (Chapter 118)')
_b = src.find('open at Q457.', _a)
assert _a > 0 and _b > _a
old = src[_a:_b + len('open at Q457.')]
assert src.count(old) == 1
_head, _sep, _next = old.partition('\n\nNEXT:')
assert _sep and _head.startswith('30. Paper 100 (Chapter 118)')
new = _head + '\n\n' + body('edit_path101.txt').rstrip('\n')
src = src.replace(old, new, 1)
print('E11 path: ok')

# E12 — researchers (1.5.6): append Paper 101's entry
old = body('edit_researchers100.txt', P102)
rep(old, old + '\n\n' + body('edit_researchers101.txt'), 'E12 researchers')

# E12b — Fei Pu's drawn novelty line, updated in place inside his
# Paper 035 entry (anchor carries the entry's own following words).
old = ('(first drawing 2026-11-23; last updated\n2026-11-23): True 0, False 0, '
       'Unknown 18,\nFiction 0. The opening balance was drawn\nfirst, at '
       '(0, 0, 0, 0): no work of hers')
new = ('(first drawing 2026-11-23; last updated\n2026-11-25): True 2, False 0, '
       'Unknown 31,\nFiction 0. The opening balance was drawn\nfirst, at '
       '(0, 0, 0, 0): no work of hers')
rep(old, new, 'E12b Pu novelty line')

# E13 — researchers count line, on its own basis
rep('THE COUNT: 498 named researchers and six companies — 468\nacross the 100 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 498 named researchers and six companies — 468\nacross the 101 papers and Fringe F001; 38 named for the studies',
    'E13 researchers count')

# E15 — checks scroll: the count and the list tail
rep('108 checks stand run', '109 checks stand run', 'E15a checks count')
rep('098, 099 and 100, Studies S004,', '099, 100 and 101, Studies S004,', 'E15b checks list')

# E16 — detection cases (1.6.2): append Paper 101's case after Paper 100's
old = body('edit_detection100.txt', P102)
rep(old, old + body('edit_detection101.txt'), 'E16 detection cases')

# E17 — drawing scroll: the per-paper blocks run newest-first, so
# Paper 101's block is prepended ahead of Paper 100's.
old = body('edit_drawing100.txt', P102)
rep(old, body('edit_drawing101.txt') + '\n\n' + old, 'E17 drawing')

# E18 — concepts: insert 1.2.1099-1.2.1106 before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = ''.join(
    f'    ("scroll", """{body(n).rstrip(chr(10))}"""),\n'
    for n in ['c1099.txt', 'c1100.txt', 'c1101.txt', 'c1102.txt',
              'c1103.txt', 'c1104.txt', 'c1105.txt', 'c1106.txt'])
src = src.replace(marker, concepts + marker, 1)
print('E18 concepts: ok')

# E19 — chapter 119 tuples at the SCROLLS tail (the builder stores
# the bare text, trailing newline stripped — read from the bytes).
# The section tuples carry the synthesis / references TEXTS
# themselves — the section advance's text is the new section's
# first scroll (leg 62's owned item).
tail_anchor = body('ch118_31.txt', P102).rstrip('\n') + '"""),\n]'
assert src.count(tail_anchor) == 1, f'SCROLLS tail anchor occurs {src.count(tail_anchor)} times'
chapter = (
    '    ("chapter", """' + body('ch119_11.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch119_12.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch119_13.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch119_14.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch119_15.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch119_16.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch119_21.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch119_22.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch119_31.txt').rstrip('\n') + '"""),\n'
    ']'
)
src = src.replace(tail_anchor, body('ch118_31.txt', P102).rstrip('\n') + '"""),\n' + chapter, 1)
print('E19 chapter: ok')

OUT.write_text(src, encoding='utf-8')
print('builder written:', OUT, len(src), 'chars')
print('new builder sha256:', hashlib.sha256(src.encode()).hexdigest())
