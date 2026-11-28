#!/usr/bin/env python3
"""Extractor edits for Paper 051. Mirrors edit_extractor_p050.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha. The registry-accuracy proof leg is
the TLUF solver (check + preserve), Lean being exiled by Will's
ruling of 2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

SRC51 = ("Paper 051 (Max Tegmark, 'Defining the mathematical family "
         "tree with a minimal programming language', "
         "tegmark.org/mathtree/mathtree.pdf, last updated "
         "2026-11-23; interactive atlas at tegmark.org/mathtree; "
         "code at github.com/mtegmark/mlisp9)")

rep('EXPECTED_SHA = "4ffe88243d65d6cc547d686819dae3b801806f68cd0a56e87828a232ec776913"',
    'EXPECTED_SHA = "8a8e4c03325aca48d8da5c4280fbcd8717d60678479c13f69fa694553719e0f5"',
    "sha")
rep('    68: "arXiv:2409.15647",',
    '    68: "arXiv:2409.15647",\n    69: "' + SRC51 + '",',
    "chapter source")
rep('''    if scroll_no <= 682:
        return "arXiv:2409.15647"''',
    '''    if scroll_no <= 682:
        return "arXiv:2409.15647"
    if scroll_no <= 696:
        return "''' + SRC51 + '"',
    "concept source")

ov69_13 = '''    "1.1.1/1.1.1/69.1.3": (
        "True",
        "verified",
        "The house check for Paper 051, run by Emise 2026-11-24: "
        "the paper's string corpus executed and its counts taken, "
        "by script (sixty-nine checks, sixty-nine exact: the "
        "paper's two worked traces -- the successor string 0ic on "
        "3 leaving 4, the minus string jibjbfid on (3, 1) leaving "
        "2; the whole of Table 3's ladder through the reference "
        "implementation mlisp.py -- the constants 1 and 2, "
        "successor, addition, subtraction, multiplication, both "
        "powers, factorials, equality, the Boolean rungs, "
        "less-than, remainder, divisibility, P and the prime "
        "test true at 2, 7 and 13 and false at 8; Figure 3's raw "
        "strings verified by construction -- the natural 3 as "
        "0000ccc, the integer 2 as 000cc0c, the integer -3 as "
        "00000cccc, the rational -2/3 as 0000ccc0000cccc; the "
        "integer addition and subtraction tableaus of Section "
        "2.3 executed through their helper strings A, R and S, "
        "and the congruence-mod-2 relation through its strings "
        "E and the equality rung; Figure 5's isomorphism pair "
        "executed both ways on six values; the seven-symbol "
        "packing executed in mlisp7.py -- addition, subtraction, "
        "the prime test; the C implementation mlisp.c compiled "
        "by the house and agreeing with the Python on five "
        "computations; all seventeen Table 3 bodies agreeing "
        "character for character with mlisp.py's Table 1; the "
        "corpus counted from the work's own data files -- the "
        "model atlas enumerating exactly 88 structures, the "
        "theory tree's 75 nodes resolving under the paper's own "
        "classification to exactly 65 theories; the internal "
        "counts 3^9 = 19,683 binary operations and the reference "
        "sequence [1]-[41]; a speed spot check on 7! consistent "
        "in order with the site's claim -- the script's "
        "first-run failures were its own misstated expectations, "
        "corrected against the held text before filing and kept "
        "in the run record) -- as recorded at 69.1.3.",
    ),
'''
ov69_16 = '''    "1.1.1/1.1.1/69.1.6": (
        "True",
        "verified",
        "The author check for Paper 051, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire and scanned "
        "(no 'phext', 'phextura', 'scroll', 'Exocortex', "
        "'Mirrorborn', 'CYOA', 'SBOR', 'Bickford'; the one "
        "'coordinate' the ordinary word, in the physics "
        "discussion of Section 3.5); its forty-one references "
        "read with it (Carnap, Post, Cohn, Hodges, the author's "
        "own ensemble-theory line of 1997-2014 -- no term or "
        "frame of Will's among them, and the work's constructions "
        "descending from the author's dated record, the tree "
        "organized from 1996 and MLISP created around 2018, as "
        "its acknowledgements state); the built tracker scanned "
        "for the surname (Tegmark absent -- the author new to the "
        "book, his standing drawn at 1.5.6 with this filing); "
        "the web searched for the author with phext in two "
        "searches (no tie; the public record only -- MIT, the "
        "Future of Life Institute, the mathematical-universe "
        "books); Will's Twitter archive (download of 2026-11-21) "
        "searched in full, tweets and likes (the surname exactly "
        "once, inside a liked tweet by another account listing "
        "level-scales -- 'Kegan 5, Tegmark 4, Kardashev 3, "
        "Kubler-Ross 2, DEFCON 1' -- the name as a scale's label; "
        "no tweet of Will's names him, the follower and following "
        "lists hold no occurrence, and there is no contact of "
        "any kind in the record -- exposure none documented, "
        "uptake none).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov69_13 + ov69_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct68_16_tail = '''the book's Dus are Yaxin Du (Paper 042) and Hanwen Du (Paper 044), different people, recorded apart",'''
ct_new = '''
    "1.1.1/1.1.1/69.1.1": "Paper 051 delta: Defining the mathematical family tree with a minimal programming language (Tegmark) -- fourteen concepts (1.2.683-1.2.696), no revision of held concepts, cluster AX founded (its first paper: mathematics as strings that run), no foundation laid, one word coined (first strings, 1.3.375), the filing made at first strings under Will's direction of 2026-11-24 -- the string corpus filed, the legible tree carried as one concept (1.2.696) -- no restructuring pass falls due (696 canonical concepts stands short of the 700 line set at Pass #31; next due Paper 057 or 700), two claims by receipt (the executed corpus and counted atlas at 69.1.3; the author check at 69.1.6), a Will-posted taking-in outside the pre-registered sample and the network queue, no seal",
    "1.1.1/1.1.1/69.1.3": "Paper 051 house check: the work's string corpus executed and counted by Emise on 2026-11-24 (sixty-nine scripted checks, sixty-nine exact: the paper's two worked traces; Table 3's ladder entire through mlisp.py; Figure 3's raw strings by construction; the integer and congruence tableaus of Section 2.3 through their helper strings; Figure 5's isomorphism pair executed both ways; the packed seven-symbol ladder in mlisp7.py; mlisp.c compiled by the house and agreeing with mlisp.py on five computations; the seventeen Table 3 bodies agreeing character for character with the implementation's Table 1; the corpus counted from the work's own data files -- 88 structures exactly, 65 theories under the paper's own classification; the script's first-run failures were its own expectations, corrected against the held text before filing)",
    "1.1.1/1.1.1/69.1.6": "Paper 051 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the surname's one occurrence in Will's Twitter archive is a label inside another account's liked list of level-scales -- not contact, not uptake; the author is new to the book",'''
rep(ct68_16_tail, ct68_16_tail + ct_new, "claim_tighten")

ev68_16_tail = '''for all four names and the work -- Fan, Du and Ramchandran absent, and two of Will's own tweets addressing @Kangwook_Lee, phext named to him on 2025-04-25)",'''
ev_new = '''
        "1.1.1/1.1.1/69.1.3": "Emise's own execution and counting of 2026-11-24 over the work's held material (the companion paper mathtree.pdf, 984,766 bytes, sha256 a8e0885a..., read entire; the reference implementations mlisp.py, mlisp7.py and mlisp.c held from the site and run, mlisp.c compiled by the house; the site's data files data.js, models_src.js, atlas_src.js, families_src.js, families_auto.js and genealogy_src.js held and counted), the check script and its run record kept with the taking-in, recorded at 69.1.3 of the built phext",
        "1.1.1/1.1.1/69.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire and scanned for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll', 'coordinate' -- no occurrence of any term of Will's, the one 'coordinate' the ordinary word; its forty-one references read with it; the built tracker scanned for the surname -- absent; the web searched for the author with phext in two searches; Will's Twitter archive of 2026-11-21 searched in full, tweets and likes -- the surname once, inside a liked list of level-scales by another account)",'''
rep(ev68_16_tail, ev68_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
