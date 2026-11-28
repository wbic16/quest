#!/usr/bin/env python3
"""Paper 099 integration: edit the tracker builder for Chapter 117.
Mirrors integrate_p100.py line for line. Every anchor asserted
exactly once; the builder's sha256 is verified before anything is
read from it (single-writer discipline). One departure from the
mirror, on the record: E1b restores Paper 097's narrative paragraph
(leg 62's E1b replaced it with Paper 098's; the paragraph stands
byte-exact in p099/texts/edit_narrative97.txt and occurs 0 times in
the live builder) ahead of Paper 098's, appending Paper 099's —
the composite stands in texts/edit_narrative99.txt, built from the
two files' bytes."""
import hashlib, pathlib, sys

RT = pathlib.Path('/home/hatch/workspace/research-tracker')
D = pathlib.Path('/home/hatch/workspace/thirst-quest/p101')
P100 = pathlib.Path('/home/hatch/workspace/thirst-quest/p100')
P99 = pathlib.Path('/home/hatch/workspace/thirst-quest/p099')
BUILDER = RT / 'build_research_phext.py'
OUT = D / 'builder_p101.py'
EXPECTED_SHA = 'e2ecd5fdde7283db01222613b2fa29cbf7a6e9b7e94e98f598ad4141dd30ce69'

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

# E1 — narrative: new head + the restored walk paragraphs
old_head = '# World-model narrative — v112 (after Paper 098, 2026-11-25)'
new_head = '# World-model narrative — v113 (after Paper 099, 2026-11-25)'
rep(old_head, new_head, 'E1a narrative head')
rep(body('edit_narrative98.txt', P100), body('edit_narrative99.txt'), 'E1b narrative body')

# E2 — source index (1.1.2): entries concatenate directly; the
# anchor is the builder's tail form of Paper 098's line, without
# the file's leading newlines.
old = body('edit_srcindex98.txt', P100)[2:]
rep(old, old + body('edit_srcindex99.txt')[2:], 'E2 source index')

# E3 — paper ledger (1.1.4): entries separated by a single newline.
i = src.find('Paper 098 — W. Casselman and M. S. Osborne (1978)')
assert i > 0
old = body('edit_ledger98.txt', P100)
assert src.count(old) == 1
src = src.replace(old, old + '\n' + body('edit_ledger99.txt'), 1)
print('E3 paper ledger: ok')

# E4 — clusters header count
rep('CLUSTERS (1075 canonical concepts after Paper 098)',
    'CLUSTERS (1085 canonical concepts after Paper 099)', 'E4 clusters header')

# E5 — cluster AR scroll: paragraphs concatenate directly; the
# anchor is Paper 098's paragraph as it stands in the builder,
# extracted by its own head and tail phrases.
_a = src.find('Paper 098 extends the cluster')
_b = src.find('filed eighteenth.', _a)
assert _a > 0 and _b > _a
old = src[_a:_b + len('filed eighteenth.')]
assert old.startswith('Paper 098 extends the cluster (Chapter 116):')
rep(old, old + body('edit_ar99.txt'), 'E5 cluster AR')

# E6 — machines (1.3.x marker scroll): append Paper 099's machine.
# The builder stores the bare text (no trailing newline before the
# closing quotes — read from the bytes), so both sides are stripped.
old = body('edit_machines98.txt', P100).rstrip('\n')
rep(old, old + '\n\n' + body('edit_machines99.txt').rstrip('\n'), 'E6 machines')

# E7 — tally (1.6.5): whole-scroll replacement
old = body('edit_tally98.txt', P100)
rep(old, body('edit_tally99.txt'), 'E7 tally')

# E8 — tally tail phrase present in the new scroll
assert 'awaiting a first drawing of the new shape.' in body('edit_tally99.txt')[-300:]
print('E8 tally tail: ok')

# E9 — references master scroll: append Paper 099's frontier note
old = body('edit_ref98.txt', P100)
rep(old, old + body('edit_ref99.txt'), 'E9 references')

# E10 — standoff line: chapters now run to 117.3.1, 116 of them
rep('and so on to 116.3.1 — 115 of them',
    'and so on to 117.3.1 — 116 of them', 'E10 standoff')

# E11 — the path (1.5.5): replace entry 28 + NEXT with entry 29 + NEXT
old = body('edit_path98.txt', P100)
rep(old, body('edit_path99.txt'), 'E11 path')

# E12 — researchers (1.5.6): append Paper 099's entry
old = body('edit_researchers98.txt', P100)
rep(old, old + '\n\n' + body('edit_researchers99.txt'), 'E12 researchers')

# E13 — researchers count line, on its own basis
rep('THE COUNT: 496 named researchers and six companies — 466\nacross the 98 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 498 named researchers and six companies — 468\nacross the 99 papers and Fringe F001; 38 named for the studies',
    'E13 researchers count')

# E15 — checks scroll: the count and the list tail
rep('106 checks stand run', '107 checks stand run', 'E15a checks count')
rep('096, 097 and 098, Studies S004,', '097, 098 and 099, Studies S004,', 'E15b checks list')

# E16 — detection cases (1.6.2): append Paper 099's case after Paper 098's
old = body('edit_detection98.txt', P100)
rep(old, old + body('edit_detection99.txt'), 'E16 detection cases')

# E17 — drawing scroll: the per-paper blocks run newest-first, so
# Paper 099's block is prepended ahead of Paper 098's.
old = body('edit_drawing98.txt', P100)
rep(old, body('edit_drawing99.txt') + '\n\n' + old, 'E17 drawing')

# E18 — concepts: insert 1.2.1076-1.2.1085 before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = ''.join(
    f'    ("scroll", """{body(n).rstrip(chr(10))}"""),\n'
    for n in ['c1076.txt', 'c1077.txt', 'c1078.txt', 'c1079.txt', 'c1080.txt',
              'c1081.txt', 'c1082.txt', 'c1083.txt', 'c1084.txt', 'c1085.txt'])
src = src.replace(marker, concepts + marker, 1)
print('E18 concepts: ok')

# E19 — chapter 117 tuples at the SCROLLS tail (the builder stores
# the bare text, trailing newline stripped — read from the bytes).
# The section tuples carry the synthesis / references TEXTS
# themselves — the section advance's text is the new section's
# first scroll (leg 62's owned item).
tail_anchor = body('ch116_31.txt', P100).rstrip('\n') + '"""),\n]'
assert src.count(tail_anchor) == 1, f'SCROLLS tail anchor occurs {src.count(tail_anchor)} times'
chapter = (
    '    ("chapter", """' + body('ch117_11.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch117_12.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch117_13.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch117_14.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch117_15.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch117_16.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch117_21.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch117_22.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch117_31.txt').rstrip('\n') + '"""),\n'
    ']'
)
src = src.replace(tail_anchor, body('ch116_31.txt', P100).rstrip('\n') + '"""),\n' + chapter, 1)
print('E19 chapter: ok')

OUT.write_text(src, encoding='utf-8')
print('builder written:', OUT, len(src), 'chars')
print('new builder sha256:', hashlib.sha256(src.encode()).hexdigest())
