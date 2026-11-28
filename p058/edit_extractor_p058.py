#!/usr/bin/env python3
"""Extractor edits for Paper 058. Mirrors edit_extractor_p057.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha. The registry-accuracy proof leg
is the TLUF solver (check + preserve), Lean being exiled by
Will's ruling of 2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

SRC58 = ("Paper 058 (HuggingFaceH4, 'AIME 2024', "
         "huggingface.co/datasets/HuggingFaceH4/aime_2024, "
         "repo HEAD 2fe88a2f1091d5048c0f36abc874fb997b3dd99a, "
         "last modified 2025-01-26)")

rep('EXPECTED_SHA = "92e1bc7e797284e8c3eafb507c2c62fa42b715cc985f7722450da55a94579daf"',
    'EXPECTED_SHA = "91d28e0136d12ad96ff6a4ddd714e4f6f1c5a44d9adb7483320384cc20e18f10"',
    "sha")
rep('submitted 2024-02-21)",',
    'submitted 2024-02-21)",\n    76: "' + SRC58 + '",',
    "chapter source")
rep('''    if scroll_no <= 768:
        return "Paper 057 (He, Luo, Bai, Hu, Thai, Shen, Hu, Han, Huang, Zhang, Liu, Qi, Liu & Sun, 'OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems', arXiv:2402.14008v2, submitted 2024-02-21)"''',
    '''    if scroll_no <= 768:
        return "Paper 057 (He, Luo, Bai, Hu, Thai, Shen, Hu, Han, Huang, Zhang, Liu, Qi, Liu & Sun, 'OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems', arXiv:2402.14008v2, submitted 2024-02-21)"
    if scroll_no <= 775:
        return "''' + SRC58 + '"',
    "concept source")

ov76_13 = '''    "1.1.1/1.1.1/76.1.3": (
        "True",
        "verified",
        "The house check for Paper 058, run by Emise 2026-11-25: "
        "the artifact's structure verified and all thirty of the "
        "key's entries re-derived from their problem statements "
        "by kept scripts (check_answers.py, check_answers2.py, "
        "check_answers3.py -- forty-one checks, forty-one exact: "
        "the census -- thirty rows, columns id, problem, "
        "solution, answer, url, year; identifiers 60 to 89 "
        "without a gap; sittings fifteen and fifteen by their "
        "urls; every answer a bare integer in [0, 999], seven "
        "zero-padded -- and the thirty derivations: exact "
        "algebra and whole enumeration for twenty-seven, exact "
        "enumeration in Q(sqrt2, sqrt3) for the dodecagon's 315 "
        "rectangles, a four-million-point root count "
        "cross-checked from the other graph for the sawtooth "
        "intersections (385), a numeric two-angle solve for the "
        "hexagon whose side reads 80.0000 from all three of the "
        "triangle's sides), and the year pair's census "
        "arithmetic by declaration through the house "
        "pre-processor's check harness (fifteen declarations, "
        "fifteen pass: the 2024 key's sum 8,762 against the "
        "2025 key's 8,344, sitting I outweighing sitting II in "
        "both years, four values shared between the keys) -- as "
        "recorded at 76.1.3, where the two configurations fixed "
        "by the artifact's own solution strings (I-14's row "
        "resting on BC; II-14's internal and external "
        "tangencies) are named.",
    ),
'''
ov76_16 = '''    "1.1.1/1.1.1/76.1.6": (
        "True",
        "verified",
        "The author check for Paper 058, run by Emise 2026-11-25 "
        "under charter rule 15: the held material scanned entire "
        "(the card and the data file's text dump -- no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', "
        "'Bickford' or 'scroll'; 'coordinate' seventeen times, "
        "all ordinary mathematics inside problems and "
        "solutions); the built tracker scanned ('HuggingFaceH4' "
        "zero times before this chapter; 'AIME 2024' five times, "
        "all citing chapters' score reports); Will's Twitter "
        "archive (export of 2026-11-21) searched entire "
        "('HuggingFaceH4', 'aime_2024' and 'AIME 2024' zero "
        "times in tweets and likes; 'HuggingFace' five times in "
        "the likes, all generic); the web searched twice, the "
        "team with phext and the team with Bickford, Exocortex "
        "and Mirrorborn (no tie in either; the one Bickford "
        "surfaced is Douglas Bickford, a different person).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov76_13 + ov76_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct75_16_tail = '''the fourteen authors are new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/76.1.1": "Paper 058 delta: AIME 2024 (HuggingFaceH4) -- a benchmark artifact: the 2024 American Invitational Mathematics Examination, sittings I and II, thirty problems in one file, derived as the 2024 slice of AI-MO's ninety-problem validation set, every row carrying its worked solution, its Art of Problem Solving source url and its parent-set identifier, its key zero-padded to the contract's width -- seven concepts (1.2.769-1.2.775), no revision of held concepts, no foundation laid, no word coined, cluster AY extended (its third paper: the country's first year pair -- the same competition as Chapter 70, one year earlier, from a different publisher), cluster J weighed and not joined (the artifact contains no mechanism; its key is consulted at grading, after the judged computation ends; 1.2.716 remains J's only resident mechanism), no restructuring pass falling due (next at Paper 060 or 780 canonical concepts), two claims by receipt (the key re-derived entire at 76.1.3 -- thirty answers of thirty, the first key in the book audited whole; the author check at 76.1.6), queue rank 22 of the reference frontier, leg 19 of the network walk and its fifth pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/76.1.3": "Paper 058 house check: the artifact's structure verified and all thirty of the key's entries re-derived from their problem statements by Emise on 2026-11-25, by kept script (forty-one checks, forty-one exact -- exact algebra and whole enumeration for twenty-seven derivations, field-exact enumeration in Q(sqrt2, sqrt3) for the dodecagon rectangles, a cross-checked root count for the sawtooth intersections, a numeric solve for the hexagon), and the year pair's census arithmetic by declaration through the house pre-processor (fifteen declarations, fifteen pass), the two configurations fixed by the artifact's own solutions named at 76.1.4",
    "1.1.1/1.1.1/76.1.6": "Paper 058 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the team's name occurs nowhere in the built tracker before this chapter and neither the team nor the set occurs in Will's Twitter archive; the author is new to the book, entered fresh at 1.5.6 as a company, the sixth in the book",'''
rep(ct75_16_tail, ct75_16_tail + ct_new, "claim_tighten")

ev75_16_tail = '''the senior authors with phext -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/76.1.3": "Emise's own recomputation of 2026-11-25 over the held artifact (README.md, 932 bytes, sha256 c1d82f78...; data/train-00000-of-00001.parquet, 81,670 bytes, sha256 26139847...), the derivations run by kept scripts kept with the taking-in (run record check_run.txt), the census declarations run through the house pre-processor's harness (run record checkfile_run.txt), recorded at 76.1.3 of the built phext",
        "1.1.1/1.1.1/76.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held material scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's, the seventeen 'coordinate' being ordinary mathematics; the built tracker scanned for 'HuggingFaceH4' -- zero times -- and 'AIME 2024' -- five times, all citing chapters; Will's Twitter archive of 2026-11-21 searched -- the team and the set zero times in tweets and likes, 'HuggingFace' five times in the likes, all generic; the web searched twice, the team with phext and the team with Bickford, Exocortex and Mirrorborn -- no tie, the one Bickford being Douglas Bickford)",'''
rep(ev75_16_tail, ev75_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
