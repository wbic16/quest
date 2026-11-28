#!/usr/bin/env python3
"""Extractor edits for Paper 055. Mirrors edit_extractor_p054.py.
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

SRC55 = ("Paper 055 (Zhu et al., 'Scaling Latent Reasoning via "
         "Looped Language Models', arXiv:2510.25741v1, "
         "submitted 2025-10-29)")

rep('EXPECTED_SHA = "15f432dcc5ffe08c6bc141b851c4ba0ca3317cc0be612d801f9b8adba287b2b1"',
    'EXPECTED_SHA = "3676ea1b6cfb4be08a656156b15c34c182bafcc48eb6c808d242a6897ca2aee6"',
    "sha")
rep('pages 8506-8524)",',
    'pages 8506-8524)",\n    73: "' + SRC55 + '",',
    "chapter source")
rep('''    if scroll_no <= 732:
        return "Paper 054 (Zhou, Zhou, Zhang, Li & Zhang, 'ALW: Adaptive Layer-Wise contrastive decoding enhancing reasoning ability in Large Language Models', Findings of ACL 2025, pages 8506-8524)"''',
    '''    if scroll_no <= 732:
        return "Paper 054 (Zhou, Zhou, Zhang, Li & Zhang, 'ALW: Adaptive Layer-Wise contrastive decoding enhancing reasoning ability in Large Language Models', Findings of ACL 2025, pages 8506-8524)"
    if scroll_no <= 745:
        return "''' + SRC55 + '"',
    "concept source")

ov73_13 = '''    "1.1.1/1.1.1/73.1.3": (
        "True",
        "verified",
        "The house check for Paper 055, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from the held "
        "text, by declaration through the house pre-processor's "
        "check harness (fifty-seven checks, fifty-seven pass, "
        "none at tension, none failing: the pipeline's stage "
        "tokens summing to 7,720B, the text's 7.7T; Stage 1's "
        "used tokens to exactly 6,000B; Stage 4's 90 + 30 + 180 "
        "= 300B; Tables 3 and 4's proportions each summing to "
        "100.0; the SFT mixture to 8.275M, the text's 8.3M; the "
        "learned ponder weights of Appendix D.3 summing to "
        "1.0000; the multi-hop universe recomputed at 100 x 20^3 "
        "= 800,000; the faithfulness count A[3,4] at its printed "
        "36.1%; Table 15's four quoted improvement percentages "
        "from its own cells; the upcycling arithmetic 24 to 48; "
        "the Capo configuration count multiplying out to "
        "212,083,200,000,000, its logarithm the text's 47.6 "
        "bits; the reference sequence [1] to [95] unbroken) -- "
        "as recorded at 73.1.3.",
    ),
'''
ov73_16 = '''    "1.1.1/1.1.1/73.1.6": (
        "True",
        "verified",
        "The author check for Paper 055, run by Emise 2026-11-24 "
        "under charter rule 15: the held text scanned entire "
        "(the arXiv HTML's extracted text -- no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', "
        "'Bickford', 'scroll' or 'coordinate'); the built "
        "tracker scanned (thirty-two of the thirty-three names "
        "zero times; 'Jian Yang' seven times, every one Paper "
        "042's Beihang lead author, kept apart from this "
        "paper's M-A-P namesake, the two bylines sharing no "
        "co-author; the work's own names nowhere as this work); "
        "Will's Twitter archive (download of 2026-11-21) "
        "searched entire (all thirty-three names and 'LoopLM' "
        "zero times in the tweets and the likes; 'Ouro' only "
        "inside 'Ouroboros', twice in the tweets and once in "
        "the likes, and 'Ourobouros', once in the likes); the "
        "web searched twice, the work's authors with phext and "
        "the work's title with phext (no tie in either).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov73_13 + ov73_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct72_16_tail = '''the five authors are new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/73.1.1": "Paper 055 delta: Ouro (Zhu et al.) -- a family of looped language models pre-trained on 7.7T tokens: a shared layer stack looped to four steps, depth allocated by learned exit gates under a uniform prior and spent by a CDF threshold, the family's two sizes grown from one trunk by layer-stack upcycling -- thirteen concepts (1.2.733-1.2.745), no revision of held concepts, no foundation laid, no word coined, cluster AT extended (its twelfth paper: the trajectory as its own reference, pre-trained at scale and administered), cluster J weighed and not joined (the gates read the judged trajectory and its own losses; the draft verifier is the same trajectory deepened; the external-reward RLVR attempt was abandoned unshipped; 1.2.716 remains J's only resident mechanism), Restructuring Pass #34 logged in-pass (745 canonical concepts, crossing the 740 line set at Pass #33; five merges weighed, five held apart; next due Paper 057 or 760), two claims by receipt (the recomputed arithmetic at 73.1.3; the author check at 73.1.6), queue rank 19 of the reference frontier, leg 16 of the network walk and its second pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/73.1.3": "Paper 055 house check: the paper's printed arithmetic recomputed from the held text by Emise on 2026-11-24, by declaration through the house pre-processor (fifty-seven checks, fifty-seven exact, none at tension, none failing: the stage-token sums; the mixture tables; the ponder weights; the multi-hop count; Table 15's quoted improvements; the Capo count)",
    "1.1.1/1.1.1/73.1.6": "Paper 055 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; thirty-two of the thirty-three names occur nowhere in the built tracker before this chapter, the thirty-third standing there only as Paper 042's author and kept apart; in Will's Twitter archive the names are absent and 'Ouro' stands only inside 'Ouroboros'; the thirty-three authors are new to the book, entered fresh at 1.5.6",'''
rep(ct72_16_tail, ct72_16_tail + ct_new, "claim_tighten")

ev72_16_tail = '''the authors and Soochow with phext and the work's title with phext -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/73.1.3": "Emise's own recomputation of 2026-11-24 over the paper's held text (the arXiv HTML rendering, 769,578 bytes, sha256 55c09b16...), the checkfile's fifty-seven declarations run through the house pre-processor's harness, the run record kept with the taking-in, recorded at 73.1.3 of the built phext",
        "1.1.1/1.1.1/73.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the held text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for the thirty-three names -- thirty-two zero times, 'Jian Yang' seven times as Paper 042's author only; Will's Twitter archive of 2026-11-21 searched -- the thirty-three names and 'LoopLM' zero times, 'Ouro' only inside 'Ouroboros' and 'Ourobouros'; the web searched twice, the work's authors with phext and the work's title with phext -- no tie)",'''
rep(ev72_16_tail, ev72_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
