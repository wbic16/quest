#!/usr/bin/env python3
"""Extractor edits for Paper 053. Mirrors edit_extractor_p052.py.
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

SRC53 = ("Paper 053 (Qwen Team, 'Qwen3 Technical Report', "
         "arXiv:2505.09388v1, submitted 2025-05-14)")

rep('EXPECTED_SHA = "7bdeec936fa81a2857a132ac6e30218a908b29bfd97f16ba988cddcc7196d0f1"',
    'EXPECTED_SHA = "596374158423235c0106d2ddf4c3b34668189da372ba347a4437d8fbd08232fe"',
    "sha")
rep('last modified 2025-02-25)",',
    'last modified 2025-02-25)",\n    71: "' + SRC53 + '",',
    "chapter source")
rep('''    if scroll_no <= 708:
        return "Paper 052 (OpenCompass, 'AIME 2025', huggingface.co/datasets/opencompass/AIME2025, repo HEAD a6ad95f611d72cf628a80b58bd0432ef6638f958, last modified 2025-02-25)"''',
    '''    if scroll_no <= 708:
        return "Paper 052 (OpenCompass, 'AIME 2025', huggingface.co/datasets/opencompass/AIME2025, repo HEAD a6ad95f611d72cf628a80b58bd0432ef6638f958, last modified 2025-02-25)"
    if scroll_no <= 721:
        return "''' + SRC53 + '"',
    "concept source")

ov71_13 = '''    "1.1.1/1.1.1/71.1.3": (
        "True",
        "verified",
        "The house check for Paper 053, run by Emise 2026-11-24: "
        "the report's printed arithmetic recomputed from the held "
        "text, by script (twenty-five checks, twenty-five exact "
        "as recomputed: the prose win-count claims counted cell "
        "by cell -- Table 3, 14 of 15 against DeepSeek-V3 and 15 "
        "of 15 against Qwen2.5-72B; Table 4, 10 of 15 against "
        "Qwen2.5-72B; Table 5, 15 of 15 twice for the 14B base "
        "and 15 of 15 for the 30B-A3B base; Table 11, 17 of 23 "
        "against DeepSeek-R1; Table 12, 18 of 23 against GPT-4o; "
        "Table 13, 17 of 23 against QwQ-32B; Table 23's RULER "
        "averages the means of their six length scores on all "
        "sixteen rows; Table 22's thirty delta annotations, "
        "twenty-nine exact and the thirtieth at 71.1.4; Tables "
        "24-35's 252 per-language averages, 243 exact and nine "
        "off by exactly 0.1 in both directions, the rounding "
        "grain; Table 10's six language counts equal to their "
        "listed tags; Table 36's counts summing to the text's 80, "
        "and 122 - 80 = 42; the printed ratios -- 35%, 60%, the "
        "tenth of the GPU hours, eleven times; Table 21's "
        "pass@64 directions read from its cells; the abstract's "
        "flagship figures equal to Table 11's cells and Table "
        "22's Stage 4 equal to Table 13's -- the script's first "
        "run passed thirteen of twenty-three, every failure its "
        "own (a one-decimal number pattern that skipped "
        "two-decimal cells and let one row consume the next "
        "row's numbers; a RULER parse misaligned on continuation "
        "rows; a misstated ThinkFollow expectation; an empty "
        "Grok cell in MATH-500's row) or the report's own "
        "tension, each corrected against the held text and the "
        "run re-made clean before filing, the failures kept in "
        "the record) -- as recorded at 71.1.3.",
    ),
'''
ov71_16 = '''    "1.1.1/1.1.1/71.1.6": (
        "True",
        "verified",
        "The author check for Paper 053, run by Emise 2026-11-24 "
        "under charter rule 15: the held text scanned entire "
        "(the report's HTML rendering -- no 'phext', 'phextura', "
        "'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', "
        "'scroll' or 'coordinate'); the built tracker scanned "
        "('Qwen' forty-six times, every one a model name -- the "
        "substrate of the AT chapters; 'Qwen Team', 'An Yang', "
        "'Junyang Lin', 'Binyuan Hui' and 'Dayiheng Liu' zero "
        "times; no standing entry to update, the team entered "
        "fresh at 1.5.6 as the book's fifth company); Will's "
        "Twitter archive (download of 2026-11-21) searched "
        "entire ('qwen' twelve times -- five in the tweets, "
        "Will's own ollama benchmarks and a fine-tune link, "
        "seven in the likes, other accounts' tweets; 'QwenLM', "
        "'Junyang', 'Binyuan' and 'An Yang' zero times); the web "
        "searched twice, the team with phext and Qwen with "
        "Bickford and the Exocortex (no tie in either).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov71_13 + ov71_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct70_16_tail = '''the company is new to the book, entered as its fourth",'''
ct_new = '''
    "1.1.1/1.1.1/71.1.1": "Paper 053 delta: Qwen3 Technical Report (Qwen Team) -- the flagship family report: six dense and two MoE models, some thirty-six trillion tokens of pre-training in three stages, a four-stage post-training pipeline for the flagships and strong-to-weak distillation for the small models -- thirteen concepts (1.2.709-1.2.721), no revision of held concepts, no foundation laid, no word coined, cluster AZ founded (its first paper: the family report, the substrate describing itself), cluster J CROSSED for the first time in the walk (the report's general RL consults a second model handed a reference answer, the verdict consumed as reward inside the loop; the reference-answer judge, 1.2.716, is J's first resident mechanism; the crossing filed by the mechanism's own chapter, Chapter 70's placement unchanged), Restructuring Pass #33 falling due in this taking-in (721 canonical concepts crossing the 720 line set at Pass #32; five merges weighed and held apart, no splits, none retired; next due Paper 057 or 740), two claims by receipt (the recomputed arithmetic at 71.1.3; the author check at 71.1.6), queue rank 17 of the reference frontier, leg 14 of the network walk, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/71.1.3": "Paper 053 house check: the report's printed arithmetic recomputed from the held text by Emise on 2026-11-24 (twenty-five scripted checks, twenty-five exact as recomputed: every prose win-count claim counted from its table -- 14 and 15 of 15 in Table 3, 10 of 15 in Table 4, 15 of 15 three times in Table 5, 17, 18 and 17 of 23 in Tables 11-13; the RULER averages on sixteen rows; Table 22's delta annotations, twenty-nine of thirty exact; 252 per-language averages, 243 exact and nine at the 0.1 rounding grain; Table 10's and Table 36's language counts and totals; the printed ratios; Table 21's pass@64 directions; the script's first run passed thirteen of twenty-three, every failure its own or a verified tension of the report's, corrected against the held text before filing)",
    "1.1.1/1.1.1/71.1.6": "Paper 053 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; 'Qwen Team' occurs nowhere in the built tracker as an author before this chapter, the family's models standing throughout as substrates; Will's Twitter archive holds the models in his own hand (his benchmarks run them) and no member of the team; the company is new to the book as an author, entered as its fifth",'''
rep(ct70_16_tail, ct70_16_tail + ct_new, "claim_tighten")

ev70_16_tail = '''no tie, the one Bickford another man)",'''
ev_new = '''
        "1.1.1/1.1.1/71.1.3": "Emise's own recomputation of 2026-11-24 over the report's held text (the arXiv HTML rendering, 986,245 bytes, sha256 db251452...), the check script and its run record kept with the taking-in, recorded at 71.1.3 of the built phext",
        "1.1.1/1.1.1/71.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the held text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for 'Qwen Team' and the named contributors -- zero occurrences as authors, the family's models standing throughout as substrates; Will's Twitter archive of 2026-11-21 searched -- 'qwen' twelve times, Will's own model runs and others' tweets, no member of the team; the web searched twice, the team with phext and Qwen with Bickford and the Exocortex -- no tie)",'''
rep(ev70_16_tail, ev70_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
