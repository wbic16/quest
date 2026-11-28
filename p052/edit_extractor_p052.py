#!/usr/bin/env python3
"""Extractor edits for Paper 052. Mirrors edit_extractor_p051.py.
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

SRC52 = ("Paper 052 (OpenCompass, 'AIME 2025', "
         "huggingface.co/datasets/opencompass/AIME2025, repo HEAD "
         "a6ad95f611d72cf628a80b58bd0432ef6638f958, last modified "
         "2025-02-25)")

rep('EXPECTED_SHA = "179489986a61cd4d44c09eb8ac9e594cbddb762506e5190762a8109046710b02"',
    'EXPECTED_SHA = "d0b3f71629a12e26ae55fbff576c35aa3644d744c01f99915b64a5d16f5d7672"',
    "sha")
rep('code at github.com/mtegmark/mlisp9)",',
    'code at github.com/mtegmark/mlisp9)",\n    70: "' + SRC52 + '",',
    "chapter source")
rep('''    if scroll_no <= 696:
        return "Paper 051 (Max Tegmark, 'Defining the mathematical family tree with a minimal programming language', tegmark.org/mathtree/mathtree.pdf, last updated 2026-11-23; interactive atlas at tegmark.org/mathtree; code at github.com/mtegmark/mlisp9)"''',
    '''    if scroll_no <= 696:
        return "Paper 051 (Max Tegmark, 'Defining the mathematical family tree with a minimal programming language', tegmark.org/mathtree/mathtree.pdf, last updated 2026-11-23; interactive atlas at tegmark.org/mathtree; code at github.com/mtegmark/mlisp9)"
    if scroll_no <= 708:
        return "''' + SRC52 + '"',
    "concept source")

ov70_13 = '''    "1.1.1/1.1.1/70.1.3": (
        "True",
        "verified",
        "The house check for Paper 052, run by Emise 2026-11-24: "
        "the benchmark artifact's key re-derived from its problem "
        "statements, by script (twenty-nine checks, twenty-nine "
        "exact: the artifact's structure -- fifteen rows in each "
        "sitting, every row's keys exactly question and answer, "
        "thirty distinct questions, twenty-nine answers bare "
        "integers in [0, 999], the repo inventory exactly the "
        "card, the two data files and the attributes file, the "
        "card's two configs naming the two files and its licence "
        "MIT; one cross-check against the book -- Chapter 57's "
        "case-study answer 821 standing in the key against "
        "sitting I's pairing problem; and twenty-two of the "
        "thirty answers recomputed from their problem statements "
        "-- sitting I: the base sum 70, the heptagon area 588 "
        "with sin of the apex angle 6/13, the flavor count 16, "
        "the lattice pairs 117, the permutations 279, the "
        "trapezoid 504, the pairing probability 821, the tangent "
        "condition 77, the rotated parabola 62, the Sudoku band "
        "81, the sawtooth sum 259 from thirty-five intersection "
        "ordinates summed exactly, the cube triples 735 by "
        "residue convolution; sitting II: the collinear area 468, "
        "the divisor sum 49, the grid colorings 82, the "
        "telescoping product 106, the nine-point arcs 336, the "
        "divisor-lcm subsets 237, the greedy coins 610, the "
        "trigonometric zeros 149 with the sine's zero level "
        "contributing nine roots not ten, the chair subsets 907, "
        "the 24-gon matchings 113 with the diameter step "
        "contributing exactly one -- the script's first run "
        "failed four of the twenty-nine, every failure its own "
        "misstated expectation, corrected against the problem "
        "statements and the run re-made clean before filing, the "
        "failures kept in the record) -- as recorded at 70.1.3.",
    ),
'''
ov70_16 = '''    "1.1.1/1.1.1/70.1.6": (
        "True",
        "verified",
        "The author check for Paper 052, run by Emise 2026-11-24 "
        "under charter rule 15: the held material scanned entire "
        "(the card and both data files -- no 'phext', 'phextura', "
        "'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', "
        "'Bickford'; 'coordinate' four times in file I, each the "
        "ordinary mathematical word inside a problem statement); "
        "the built tracker scanned for 'OpenCompass' (zero "
        "occurrences before this chapter -- the artifact entered "
        "the reference queue from Chapter 56's paper's held "
        "bibliography and the chapter scrolls never carried the "
        "publisher's name; no standing entry to update, the "
        "company entered fresh at 1.5.6 as the book's fourth); "
        "Will's Twitter archive (download of 2026-11-21) searched "
        "entire -- tweets, likes, follower and following lists, "
        "direct messages, community tweets (zero occurrences); "
        "the web searched twice, the organization with phext and "
        "the organization with Bickford (no tie in either; the "
        "one Bickford surfaced is Freddie Bickford Smith, an "
        "Oxford machine-learning researcher, a different person, "
        "kept apart).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov70_13 + ov70_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct69_16_tail = '''the author is new to the book",'''
ct_new = '''
    "1.1.1/1.1.1/70.1.1": "Paper 052 delta: AIME 2025 (OpenCompass) -- a benchmark artifact, not a paper: the AIME of February 2025 transcribed as data, thirty problems in two sittings -- twelve concepts (1.2.697-1.2.708), no revision of held concepts, no foundation laid, no word coined, cluster AY founded (its first paper: the answer key, the measure as a fixed table), cluster J weighed from the reference's side and held un-crossed (the key is the stored table the crossing condition names, but the condition governs mechanisms and this work contains none; Q242 keeps the seam open), Restructuring Pass #32 falling due in this taking-in (708 canonical concepts crossing the 700 line set at Pass #31; five merges weighed and held apart, no splits, none retired; next due Paper 057 or 720), two claims by receipt (the re-derived key at 70.1.3; the author check at 70.1.6), queue rank 16 of the reference frontier, leg 13 of the network walk, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/70.1.3": "Paper 052 house check: the artifact's key re-derived from its problem statements by Emise on 2026-11-24 (twenty-nine scripted checks, twenty-nine exact: the artifact's structure -- fifteen rows per sitting, row keys exactly question and answer, thirty distinct questions, twenty-nine bare-integer answers in [0, 999], the repo inventory and the card's configs and MIT licence; Chapter 57's case-study answer 821 found standing in the key; twenty-two of the thirty answers recomputed from their problem statements -- twelve of sitting I, ten of sitting II; the script's first run failed four checks, every failure its own misstated expectation, corrected against the problem statements before filing)",
    "1.1.1/1.1.1/70.1.6": "Paper 052 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; 'OpenCompass' occurs nowhere in the built tracker before this chapter and not at all in Will's Twitter archive; the web's one Bickford in the organization's company is Freddie Bickford Smith, a different person, kept apart; the company is new to the book, entered as its fourth",'''
rep(ct69_16_tail, ct69_16_tail + ct_new, "claim_tighten")

ev69_16_tail = '''the surname once, inside a liked list of level-scales by another account)",'''
ev_new = '''
        "1.1.1/1.1.1/70.1.3": "Emise's own recomputation of 2026-11-24 over the artifact's held material (README.md, 448 bytes, sha256 43ac9ef2...; aime2025-I.jsonl, 5,764 bytes, sha256 b91b3c96...; aime2025-II.jsonl, 6,285 bytes, sha256 16a2dcfb...; the repo's API record held beside them), the check script and its run record kept with the taking-in, recorded at 70.1.3 of the built phext",
        "1.1.1/1.1.1/70.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the held material scanned entire for 'phext', 'phextura', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' and 'coordinate' -- no term of Will's, the four 'coordinate' occurrences the ordinary word inside problem statements; the built tracker scanned for 'OpenCompass' -- zero occurrences before this chapter; Will's Twitter archive of 2026-11-21 searched entire -- tweets, likes, follower and following lists, direct messages, community tweets -- zero occurrences; the web searched twice, the organization with phext and with Bickford -- no tie, the one Bickford another man)",'''
rep(ev69_16_tail, ev69_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
