#!/usr/bin/env python3
"""Extractor edits for Paper 060. Mirrors edit_extractor_p059.py.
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

SRC60 = ("Paper 060 (Yang, Lee, Nowak & Papailiopoulos, "
         "'Looped Transformers are Better at Learning "
         "Learning Algorithms', arXiv:2311.12424v3, "
         "submitted 2023-11-21)")

rep('EXPECTED_SHA = "e7be994dccfc9cc297843b1ae93f7b221ef527f8e076d6f1832b0ced4eb908aa"',
    'EXPECTED_SHA = "9ee1c401923393d741ec40e8643ddc0627fcf84f74ee6bab52ab33c6616e0539"',
    "sha")
rep('last modified 2025-01-26)",',
    'last modified 2025-01-26)",\n    78: "' + SRC60 + '",',
    "chapter source")
rep('''    if scroll_no <= 783:
        return "Paper 059 (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine, 'Guiding a Diffusion Model with a Bad Version of Itself', arXiv:2406.02507v3, submitted 2024-06-04)"''',
    '''    if scroll_no <= 783:
        return "Paper 059 (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine, 'Guiding a Diffusion Model with a Bad Version of Itself', arXiv:2406.02507v3, submitted 2024-06-04)"
    if scroll_no <= 790:
        return "''' + SRC60 + '"',
    "concept source")

ov78_13 = '''    "1.1.1/1.1.1/78.1.3": (
        "True",
        "verified",
        "The house check for Paper 060, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed by declaration "
        "through the house pre-processor's check harness "
        "(p060.check -- ten declarations, ten pass: the parameter "
        "counts 0.79M of 9.48M = 0.0833, the abstract's 'less than "
        "10%', and their ratio exactly 12.00, the '1/12' of "
        "Figures 2 and 10; Appendix B's two censuses, the "
        "decision tree's 2^(4+1) - 1 = 31 and the 2-layer "
        "network's 21 x 100 = 2,100; Section 5.4's printed solver "
        "errors at 40 in-context samples, the looped 6.12e-04 "
        "below the standard transformer's 0.0017 by 2.78 and "
        "above the Lasso's 1.32e-04 by 4.64, as the paper's own "
        "clarification states) -- as recorded at 78.1.3, where "
        "the results themselves, training runs and probings, are "
        "named as not rerunnable from this desk and stand "
        "attributed, and the two hand counts (the bibliography's "
        "60 entries; Appendix G's Table 2 census, 6-3-1) are "
        "recorded as hand work",
    ),
'''
ov78_16 = '''    "1.1.1/1.1.1/78.1.6": (
        "True",
        "verified",
        "The author check for Paper 060, run by Emise 2026-11-25 "
        "under charter rule 15: the held paper scanned entire "
        "(no 'phext', 'phextura', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR', 'Bickford' or 'scroll'; 'coordinate' "
        "three times, the decision tree's branching coordinate "
        "of Appendix A and its evaluation); the built tracker "
        "scanned for all four names ('Nowak' and "
        "'Papailiopoulos' zero; 'Liu Yang' zero -- the book's "
        "Yangs are other people; Kangwook Lee present as a "
        "co-author of Papers 043 and 050); Will's Twitter "
        "archive (export of 2026-11-21) searched entire (Nowak, "
        "Papailiopoulos and 'Liu Yang' zero in tweets and likes; "
        "Kangwook Lee exactly as already recorded -- Will's "
        "tweets of 2024-09-27 and 2025-04-25 addressing him, "
        "the second naming phext, documented at 61.1.6 and "
        "68.1.6 as contact with no uptake); the web searched "
        "twice, the authors with phext and the authors with "
        "Bickford, Exocortex and Mirrorborn (no tie in either; "
        "the searches surface the group's own University of "
        "Wisconsin record and Lee's public CV)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov78_13 + ov78_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct77_16_tail = '''all six authors are new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/78.1.1": "Paper 060 delta: the learned learning algorithm (Yang, Lee, Nowak & Papailiopoulos) -- one transformer block looped on its own output under input injection, trained on a truncated window of its iterates until the loop is an iterative solver and its fixed point is the prompt's fit -- seven concepts (1.2.784-1.2.790), one foundation laid (1.3.376, fixed-point iteration), one held concept revised (1.2.680, input injection, grounded in this its source paper), no word coined, cluster AT extended (its fourteenth paper, and its ancestor: the 2023 construction the modern looped line descends from, filed after its descendants), cluster J weighed and not joined (the loop consults no reference for a verdict; its read-out is the iterate itself; 1.2.716 remains J's only resident mechanism), Restructuring Pass #37 run in-pass (Paper 060 was its own trigger; five merges weighed, all held apart, including the re-weighing of 1.2.680 into 1.2.594), two claims by receipt (the printed arithmetic recomputed at 78.1.3 -- ten declarations, ten exact; the author check at 78.1.6), queue rank 24 of the reference frontier, leg 21 of the network walk and its eighth pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/78.1.3": "Paper 060 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-25 by declaration through the house pre-processor (ten declarations, ten pass -- the parameter ratio exactly 12 and the looped share 0.0833; Appendix B's parameter censuses 31 and 2,100; Section 5.4's solver-error relations 2.78 and 4.64), the results themselves named at 78.1.4 as figure-carried and not rerunnable from this desk, and the bibliography and OpenML counts recorded as hand work",
    "1.1.1/1.1.1/78.1.6": "Paper 060 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; three authors new to the book, entered fresh at 1.5.6; the fourth, Kangwook Lee, a returning author (Papers 043 and 050) whose documented contact -- Will's two tweets, the second naming phext -- stands as recorded since Paper 043, with no uptake",'''
rep(ct77_16_tail, ct77_16_tail + ct_new, "claim_tighten")

ev77_16_tail = '''Lehtinen's handle once in a tweet of 2017-10-28; the web searched twice, the authors with phext and with Bickford, Exocortex and Mirrorborn -- no tie, the one Bickford being Douglas Bickford)",'''
ev_new = '''
        "1.1.1/1.1.1/78.1.3": "Emise's own recomputation of 2026-11-25 over the held paper (arXiv:2311.12424v3, HTML form, 348,744 bytes, sha256 297a9219...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt), recorded at 78.1.3 of the built phext",
        "1.1.1/1.1.1/78.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's, the three 'coordinate' being Appendix A's branching coordinate and its evaluation; the built tracker scanned for all four names -- 'Nowak' and 'Papailiopoulos' zero, 'Liu Yang' zero, Kangwook Lee present as a co-author of Papers 043 and 050; Will's Twitter archive of 2026-11-21 searched entire -- the three new authors zero in tweets and likes, Kangwook Lee in exactly the two tweets already of record, 2024-09-27 and 2025-04-25; the web searched twice, the authors with phext and with Bickford, Exocortex and Mirrorborn -- no tie)",'''
rep(ev77_16_tail, ev77_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
