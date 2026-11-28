#!/usr/bin/env python3
"""Extractor edits for Paper 061. Mirrors edit_extractor_p060.py.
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

SRC61 = ("Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & "
         "Yih, 'Trusting Your Evidence: Hallucinate Less with "
         "Context-aware Decoding', arXiv:2305.14739v1, "
         "submitted 2023-05-24)")

rep('EXPECTED_SHA = "787713649aaf4473fbb6e9125b56098b42010c56c2f59d2c8f7eac95b28ddf94"',
    'EXPECTED_SHA = "98673f1fb1a1e139970ea78c79c4fe477447ca55f2121d9244bc2bea9019af35"',
    "sha")
rep('    78: "Paper 060 (Yang, Lee, Nowak & Papailiopoulos, \'Looped Transformers are Better at Learning Learning Algorithms\', arXiv:2311.12424v3, submitted 2023-11-21)",',
    '    78: "Paper 060 (Yang, Lee, Nowak & Papailiopoulos, \'Looped Transformers are Better at Learning Learning Algorithms\', arXiv:2311.12424v3, submitted 2023-11-21)",\n    79: "' + SRC61 + '",',
    "chapter source")
rep('''    if scroll_no <= 790:
        return "Paper 060 (Yang, Lee, Nowak & Papailiopoulos, 'Looped Transformers are Better at Learning Learning Algorithms', arXiv:2311.12424v3, submitted 2023-11-21)"''',
    '''    if scroll_no <= 790:
        return "Paper 060 (Yang, Lee, Nowak & Papailiopoulos, 'Looped Transformers are Better at Learning Learning Algorithms', arXiv:2311.12424v3, submitted 2023-11-21)"
    if scroll_no <= 799:
        return "''' + SRC61 + '"',
    "concept source")

ov79_13 = '''    "1.1.1/1.1.1/79.1.3": (
        "True",
        "verified",
        "The house check for Paper 061, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed by declaration "
        "through the house pre-processor's check harness "
        "(p061.check -- fourteen declarations, fourteen pass: the "
        "LLaMA-30B CNN-DM factKB ratio 87.8/76.8 = 1.1432, the "
        "abstract's '14.3%' exact; the GPT-Neo 20B conflict ratios "
        "57.3/37.1 = 1.5445, the printed '54.4%', and 36.8/16.1 = "
        "2.2857, the printed '128%'; the two candidate referents "
        "of the introduction's '2.9x' recomputed at 3.9271 and "
        "1.9612, neither closing; the independence property's "
        "coefficient identity (1 + alpha) - alpha = 1 at the "
        "paper's summarization setting) -- as recorded at 79.1.3, "
        "where the results themselves, generation runs over four "
        "model families, are named as not rerunnable from this "
        "desk and stand attributed, the two prose percentages "
        "that fail against Table 2 and the unreferented "
        "multiplier are carried as caveats at 79.1.4, and the "
        "two hand counts (the win censuses of Tables 2 and 3, 48 "
        "of 48 and 22 of 24; the bibliography's 34 entries) are "
        "recorded as hand work",
    ),
'''
ov79_16 = '''    "1.1.1/1.1.1/79.1.6": (
        "True",
        "verified",
        "The author check for Paper 061, run by Emise 2026-11-25 "
        "under charter rule 15: the held paper scanned entire "
        "(no 'phext', 'phextura', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR', 'Bickford' or 'scroll', and no "
        "'coordinate' either); the built tracker scanned for all "
        "six names (all zero -- the book's Shis and Hans are "
        "other people, and the two senior names ride only in the "
        "queue's record of Li et al. 2022); Will's Twitter "
        "archive (export of 2026-11-21) searched entire as data "
        "(all six names and the printed handles swj0419 and "
        "xhan77 zero in tweets and likes; the substring 'yih' "
        "only inside t.co shortlinks and the handle @yihyunCS, "
        "another person; the single 'context-aware' like an "
        "unrelated writing-hints post); the web searched twice, "
        "the authors with phext and the paper with Bickford, "
        "Exocortex and Mirrorborn (no tie in either; the "
        "searches surface the group's own ACL Anthology record "
        "and the paper's survey citations)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov79_13 + ov79_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct78_16_tail = '''stands as recorded since Paper 043, with no uptake",'''
ct_new = '''
    "1.1.1/1.1.1/79.1.1": "Paper 061 delta: context-aware decoding (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih) -- one model run twice per token, with its context and without it, the logit streams combined (1 + alpha) against alpha so the context's pointwise mutual information with the token is amplified and the prior, modelled as the withheld-context distribution, is taxed -- nine concepts (1.2.791-1.2.799), one foundation laid (1.3.377, pointwise mutual information), no held concept revised, no word coined, cluster AT extended (its fifteenth paper; the contrast line named a sub-country within it -- five chapter filings over six shapes of reference), cluster J weighed and not joined (the reference is the judged object itself under a withheld input, and the contrast steers rather than rendering a verdict; 1.2.716 remains J's only resident mechanism), no restructuring due (next trigger Paper 065 or 820 concepts), two claims by receipt (the printed arithmetic recomputed at 79.1.3 -- fourteen declarations, fourteen exact; the author check at 79.1.6), queue rank 25 of the reference frontier, leg 22 of the network walk and its ninth pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/79.1.3": "Paper 061 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-25 by declaration through the house pre-processor (fourteen declarations, fourteen pass -- the factKB ratio 1.1432 exact against the abstract's 14.3%; the conflict ratios 1.5445 and 2.2857 exact against the printed 54.4% and 128%; the '2.9x' referents recomputed at 3.9271 and 1.9612; the independence coefficient identity exact), the results themselves named at 79.1.4 as not rerunnable from this desk, the two failing prose percentages and the unreferented multiplier carried as caveats there, and the win censuses and bibliography count recorded as hand work",
    "1.1.1/1.1.1/79.1.6": "Paper 061 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all six authors new to the book, entered fresh at 1.5.6",'''
rep(ct78_16_tail, ct78_16_tail + ct_new, "claim_tighten")

ev78_16_tail = '''Kangwook Lee in exactly the two tweets already of record, 2024-09-27 and 2025-04-25; the web searched twice, the authors with phext and with Bickford, Exocortex and Mirrorborn -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/79.1.3": "Emise's own recomputation of 2026-11-25 over the held paper (arXiv:2305.14739v1, HTML form, 140,217 bytes, sha256 6a936e12...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt), recorded at 79.1.3 of the built phext",
        "1.1.1/1.1.1/79.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's, and no 'coordinate'; the built tracker scanned for all six names -- all zero, their surnames present only for others; Will's Twitter archive of 2026-11-21 searched entire as data -- all six names and both printed handles zero in tweets and likes, the 'yih' substrings being shortlinks and another person's handle, and the one 'context-aware' like an unrelated writing-hints post; the web searched twice, the authors with phext and the paper with Bickford, Exocortex and Mirrorborn -- no tie)",'''
rep(ev78_16_tail, ev78_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
