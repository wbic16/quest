#!/usr/bin/env python3
"""Paper 098 integration: edit the tracker builder for Chapter 116.
Mirrors integrate_p099.py line for line. Every anchor asserted
exactly once; the builder's sha256 is verified before anything is
read from it (single-writer discipline)."""
import hashlib, pathlib, sys

RT = pathlib.Path('/home/hatch/workspace/research-tracker')
D = pathlib.Path('/home/hatch/workspace/thirst-quest/p100')
P99 = pathlib.Path('/home/hatch/workspace/thirst-quest/p099')
P97 = pathlib.Path('/home/hatch/workspace/thirst-quest/p097')
BUILDER = RT / 'build_research_phext.py'
OUT = D / 'builder_p100.py'
EXPECTED_SHA = '4efd52e5cca3a1449294c8a8f5e3fc008aeaef14a795d997e8852b70e756dd02'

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

# E1 — narrative: new head + new walk paragraph
old_head = '# World-model narrative — v111 (after Paper 097, 2026-11-25)'
new_head = '# World-model narrative — v112 (after Paper 098, 2026-11-25)'
rep(old_head, new_head, 'E1a narrative head')
rep(body('edit_narrative97.txt', P99), body('edit_narrative98.txt'), 'E1b narrative body')

# E2 — source index (1.1.2): entries concatenate directly (live bytes:
# '...Chapter 115.Paper 098 — ...'); the anchor is the builder's tail
# form of Paper 097's line, without the file's leading newlines.
old = body('edit_srcindex97.txt', P99)[2:]
rep(old, old + body('edit_srcindex98.txt')[2:], 'E2 source index')

# E3 — paper ledger (1.1.4): entries separated by a single newline
# (live bytes: '...canonical concepts.\nPaper 097 — ...').
i = src.find('Paper 097 — C. Nastasescu and F. Van Oystaeyen (1979)')
assert i > 0
old = body('edit_ledger97.txt', P99)
assert src.count(old) == 1
src = src.replace(old, old + '\n' + body('edit_ledger98.txt'), 1)
print('E3 paper ledger: ok')

# E4 — clusters header count
rep('CLUSTERS (1073 canonical concepts after Paper 097)',
    'CLUSTERS (1075 canonical concepts after Paper 098)', 'E4 clusters header')

# E5 — cluster AR scroll: paragraphs concatenate directly (live
# bytes: '...filed sixteenth.Paper 097 extends...'); the anchor is
# Paper 097's paragraph as it stands in the builder, extracted by
# its own head and tail phrases.
_a = src.find('Paper 097 extends the cluster')
_b = src.find('filed seventeenth.', _a)
assert _a > 0 and _b > _a
old = src[_a:_b + len('filed seventeenth.')]
assert old.startswith('Paper 097 extends the cluster (Chapter 115):')
rep(old, old + body('edit_ar98.txt'), 'E5 cluster AR')

# E6 — machines (1.3.x marker scroll): append Paper 098's machine.
# The builder stores the bare text (no trailing newline before the
# closing quotes — read from the bytes), so both sides are stripped.
old = body('edit_machines97.txt', P99).rstrip('\n')
rep(old, old + '\n\n' + body('edit_machines98.txt').rstrip('\n'), 'E6 machines')

# E7 — tally (1.6.5): whole-scroll replacement
old = body('edit_tally97.txt', P99)
rep(old, body('edit_tally98.txt'), 'E7 tally')

# E8 — tally tail phrase present in the new scroll
assert 'awaiting a first drawing of the new shape.' in body('edit_tally98.txt')[-300:]
print('E8 tally tail: ok')

# E9 — references master scroll: append Paper 098's frontier note
old = body('edit_ref97.txt', P99)
rep(old, old + body('edit_ref98.txt'), 'E9 references')

# E10 — standoff line: chapters now run to 116.3.1, 115 of them
rep('and so on to 115.3.1 — 114 of them',
    'and so on to 116.3.1 — 115 of them', 'E10 standoff')

# E11 — the path (1.5.5): replace entry 27 + NEXT with entry 28 + NEXT
old = body('edit_path97.txt', P99)
rep(old, body('edit_path98.txt'), 'E11 path')

# E12 — researchers (1.5.6): append Paper 098's entry
old = body('edit_researchers97.txt', P99)
rep(old, old + '\n\n' + body('edit_researchers98.txt'), 'E12 researchers')

# E13 — researchers count line, on its own basis
rep('THE COUNT: 495 named researchers and six companies — 465\nacross the 97 papers and Fringe F001; 38 named for the studies',
    'THE COUNT: 496 named researchers and six companies — 466\nacross the 98 papers and Fringe F001; 38 named for the studies',
    'E13 researchers count')

# (No E14: the live bytes hold ONE detection-cases sequence — the
# Research Oracle detection-list scroll, cases running consecutively
# — maintained by E16 alone. An earlier draft of this script carried
# a phantom second append anchored on the #105 tail phrase, which
# is that same scroll's tail; removed before any build.)

# E15 — checks scroll: the count and the list tail
rep('105 checks stand run', '106 checks stand run', 'E15a checks count')
rep('095, 096 and 097, Studies S004,', '096, 097 and 098, Studies S004,', 'E15b checks list')

# E16 — detection cases (1.6.2): append Paper 098's case after Paper 097's
old = body('edit_detection97.txt', P99)
rep(old, old + body('edit_detection98.txt'), 'E16 detection cases')

# E17 — drawing scroll: the per-paper blocks run newest-first (live
# bytes: P097, P096, P095, P094 in that order), so Paper 098's block
# is prepended ahead of Paper 097's.
old = body('edit_drawing97.txt', P99)
rep(old, body('edit_drawing98.txt') + '\n\n' + old, 'E17 drawing')

# E18 — concepts: insert 1.2.1074-1.2.1075 before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = ''.join(
    f'    ("scroll", """{body(n).rstrip(chr(10))}"""),\n'
    for n in ['c1074.txt', 'c1075.txt'])
src = src.replace(marker, concepts + marker, 1)
print('E18 concepts: ok')

# E19 — chapter 116 tuples at the SCROLLS tail (the builder stores
# the bare text, trailing newline stripped — read from the bytes)
tail_anchor = body('ch115_31.txt', P99).rstrip('\n') + '"""),\n]'
assert src.count(tail_anchor) == 1, f'SCROLLS tail anchor occurs {src.count(tail_anchor)} times'
# The section tuples carry the synthesis / references TEXTS
# themselves (live bytes for Ch 115: ("section", """# 115.2.1 —
# Synthesis: ...""") and ("section", """# 115.3.1 — References
# ...""")) — the section advance's text is the new section's first
# scroll. An earlier draft of this block gave the sections bare
# heading texts plus separate scrolls, shifting 116.2.1/116.3.1 and
# minting two spurious entries; caught by the extraction leg
# (+2 Unknown/attributed against the pre-registration) and rebuilt
# entire in this form.
chapter = (
    '    ("chapter", """' + body('ch116_11.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch116_12.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch116_13.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch116_14.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch116_15.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch116_16.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch116_21.txt').rstrip('\n') + '"""),\n'
    '    ("scroll", """' + body('ch116_22.txt').rstrip('\n') + '"""),\n'
    '    ("section", """' + body('ch116_31.txt').rstrip('\n') + '"""),\n'
    ']'
)
src = src.replace(tail_anchor, body('ch115_31.txt', P99).rstrip('\n') + '"""),\n' + chapter, 1)
print('E19 chapter: ok')

OUT.write_text(src, encoding='utf-8')
print('builder written:', OUT, len(src), 'chars')
print('new builder sha256:', hashlib.sha256(src.encode()).hexdigest())
