#!/usr/bin/env python3
"""Extractor edits for Paper 064. Mirrors edit_extractor_p063.py.
EXPECTED_SHA is the Phase A build; after the section-4 regen
and rebuild it is re-pointed at the final sha and the extractor
re-run (the standing flow). The registry-accuracy proof leg is
the TLUF solver (check + preserve), Lean being exiled by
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

SRC64 = ("Paper 064 (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, "
         "Banerjee & Qin, 'Beyond Parameters: Exploring Virtual "
         "Logic Depth for Scaling Laws', arXiv:2506.18233v3, "
         "submitted 2025-06-23)")

rep('EXPECTED_SHA = "9818e200e88c6045931eddeda20d3388616e13b78bbfce83458b9060bf53fd24"',
    'EXPECTED_SHA = "0392c1b2bd48050b2e4523b45396d1fa5147008025b22bf609d9abd6a814f473"',
    "sha")
rep('    81: "Paper 063 (O\'Brien & Lewis, \'Contrastive Decoding Improves Reasoning in Large Language Models\', arXiv:2309.09117v2, submitted 2023-09-17)",',
    '    81: "Paper 063 (O\'Brien & Lewis, \'Contrastive Decoding Improves Reasoning in Large Language Models\', arXiv:2309.09117v2, submitted 2023-09-17)",\n    82: "' + SRC64 + '",',
    "chapter source")
rep('''    if scroll_no <= 816:
        return "Paper 063 (O'Brien & Lewis, 'Contrastive Decoding Improves Reasoning in Large Language Models', arXiv:2309.09117v2, submitted 2023-09-17)"''',
    '''    if scroll_no <= 816:
        return "Paper 063 (O'Brien & Lewis, 'Contrastive Decoding Improves Reasoning in Large Language Models', arXiv:2309.09117v2, submitted 2023-09-17)"
    if scroll_no <= 820:
        return "''' + SRC64 + '"',
    "concept source")

ov82_13 = '''    "1.1.1/1.1.1/82.1.3": (
        "True",
        "verified",
        "The house check for Paper 064, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed by declaration "
        "through the house pre-processor's check harness "
        "(p064.check -- forty-two declarations, forty-two pass, "
        "every sum declared as a chain of two-term steps under "
        "the standing rule from leg 24, the harness's arith "
        "parser being positional; Table 3's category sums 984.9, "
        "397.98 and 1,021.8 closing to the total 2,404.68 million "
        "tokens; Table 2's five deltas +5.00, +2.52, +3.34, +1.73 "
        "and +1.86; Table 1's headline gain 70.7 - 46.3 = 24.4, "
        "the conceded dip 62.1 - 61.6 = 0.5, and the unquoted "
        "harms 2.4, 5.4, 7.2, 1.3 and 3.0 against their cells; "
        "Table 7's placement differences 2.2 and 6.3; the "
        "capacity design identities 640,000 x 15.6 = 9,984,000 "
        "and 2 x 5,000,000 = 10,000,000; the LoRA ratio 6,078,464 "
        "/ 3,218,828,288 = 0.001888) -- as recorded at 82.1.3, "
        "where the results themselves, training runs over GPT-2 "
        "and LLaMA-3.2-3B, are named as not rerunnable from this "
        "desk and stand attributed, the three summary overruns "
        "(Section 4.3's blanket claim against Table 1's six "
        "below-base cells; the corpus's printed 2.3 billion "
        "against its table's 2,404.68 million; the headline "
        "comparison's figure-only 61.15 baseline) are carried as "
        "caveats at 82.1.4 with the declarations stating the "
        "recomputations, and the hand work (the full "
        "recomputation record p064/verify_tables.py -- Table 1's "
        "monotonicity audit, the exact entropy values, Table 2's "
        "small-denominator readings and both mod-23 worked "
        "examples; the bibliography's 50 references parsed and "
        "classified by p064/refs_frontier.py, its probable tier "
        "hand-verified by title identity) is recorded as hand "
        "work",
    ),
'''
ov82_16 = '''    "1.1.1/1.1.1/82.1.6": (
        "True",
        "verified",
        "The author check for Paper 064, run by Emise 2026-11-25 "
        "under charter rule 15: the held paper scanned entire "
        "(no 'phext', 'phextura', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR', 'Bickford' or 'scroll', and no "
        "'coordinate' either); the built tracker scanned for "
        "all nine names (each zero; the book's Tianyus are "
        "Tianyu Zheng of Paper 042 and Tianyu Zhang of Paper "
        "055, its Hanwen is Hanwen Du of Paper 044; the "
        "surnames' hits -- Zhang 105, Zhou 46, Shi 41, Qin 17, "
        "Zhu 16 -- are other researchers and bibliography "
        "bylines, and 'Duan' and 'Banerjee' occur nowhere); "
        "Will's Twitter archive (export of 2026-11-21) searched "
        "entire as data (77,512 texts; all nine names, the "
        "paper's title and the phrase 'virtual logic depth' "
        "zero in tweets and likes, the few surname hits being "
        "substrings of other words); the web searched twice, "
        "the authors with the paper and with phext, Bickford "
        "and Exocortex (no tie in either; the first surfaces "
        "the paper itself, its arXiv record, its ICLR 2026 "
        "review mirror and independent discussion, the second "
        "unrelated same-name records entire)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov82_13 + ov82_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct81_16_tail = '''    "1.1.1/1.1.1/81.1.6": "Paper 063 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; O'Brien new to the book, entered fresh at 1.5.6; Lewis returning from Paper 061, his vector updated not redrawn",'''
ct_new = '''
    "1.1.1/1.1.1/82.1.1": "Paper 064 delta: virtual logical depth for scaling laws (Zhu et al.) -- the looped transformer taken as a scaling dimension, its yield split into knowledge capacity (flat under repetition, read by absorbed entropy) and reasoning (rising with effective depth) -- four concepts (1.2.817-1.2.820), no foundation laid, no held concept revised, no word coined, cluster AT extended (its eighteenth paper; the founding object measured, not through the contrast line, no new shape of reference), cluster J weighed and not joined (the work's verdicts are its benchmarks' answer keys, consulted by the experimenters after the runs, inside no computation; 1.2.716 remains J's only resident mechanism), the filing landing exactly on the restructuring trigger of 820 canonical concepts (reached, not crossed; the pass falls due at Paper 065), two claims by receipt (the printed arithmetic recomputed at 82.1.3 -- forty-two declarations, forty-two pass; the author check at 82.1.6), queue rank 28 of the reference frontier, leg 25 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/82.1.3": "Paper 064 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-25 by declaration through the house pre-processor (forty-two declarations, forty-two pass -- Table 3's sums closing to 2,404.68 million tokens, Table 2's five deltas and Table 1's relations exact, the capacity design identities and the LoRA ratio as printed), the declarations written as two-term chains under the standing rule from leg 24, the results themselves named at 82.1.1 as not rerunnable from this desk, the three summary overruns carried as caveats at 82.1.4, and the full recomputation record and the bibliography's 50 references recorded as hand work",
    "1.1.1/1.1.1/82.1.6": "Paper 064 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all nine authors new to the book, entered fresh at 1.5.6",'''
rep(ct81_16_tail, ct81_16_tail + ct_new, "claim_tighten")

ev81_tail = '''the O'Brien hits being other people and the five 'Lewis' hits C.S. Lewis, Daniel Day-Lewis and their like; the web searched twice, the authors with the paper and with phext, Bickford and Exocortex -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/82.1.3": "Emise's own recomputation of 2026-11-25 over the held paper (arXiv:2506.18233v3, HTML form, 271,935 bytes, sha256 1a317a3c...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt), every arith declaration a two-term chain, recorded at 82.1.3 of the built phext",
        "1.1.1/1.1.1/82.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for all nine names -- each zero, the book's Tianyus and Hanwen being other people and 'Duan' and 'Banerjee' absent entire; Will's Twitter archive of 2026-11-21 searched entire as data -- 77,512 texts, all nine names, the paper's title and 'virtual logic depth' zero in tweets and likes; the web searched twice, the authors with the paper and with phext, Bickford and Exocortex -- no tie)",'''
rep(ev81_tail, ev81_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
