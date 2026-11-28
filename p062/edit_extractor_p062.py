#!/usr/bin/env python3
"""Extractor edits for Paper 062. Mirrors edit_extractor_p061.py.
EXPECTED_SHA is the Phase A build; the phext does not change in
Phase B, so it is also the final sha. The registry-accuracy
proof leg is the TLUF solver (check + preserve), Lean being
exiled by Will's ruling of 2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

SRC62 = ("Paper 062 (Sanchez, Fan, Spangher, Levi, "
         "Ammanamanchi & Biderman, 'Stay on Topic with "
         "Classifier-Free Guidance', arXiv:2306.17806v1, "
         "submitted 2023-06-30)")

rep('EXPECTED_SHA = "2f9f24a02df00fc3905ed2436ffff8f8e4846956b32808488191d45599ad1e36"',
    'EXPECTED_SHA = "6c6b4092bf5d3680787b59568cbb035cf802e7627a820c0f6ba966eab37bb31a"',
    "sha")
rep('    79: "Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, \'Trusting Your Evidence: Hallucinate Less with Context-aware Decoding\', arXiv:2305.14739v1, submitted 2023-05-24)",',
    '    79: "Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, \'Trusting Your Evidence: Hallucinate Less with Context-aware Decoding\', arXiv:2305.14739v1, submitted 2023-05-24)",\n    80: "' + SRC62 + '",',
    "chapter source")
rep('''    if scroll_no <= 799:
        return "Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, 'Trusting Your Evidence: Hallucinate Less with Context-aware Decoding', arXiv:2305.14739v1, submitted 2023-05-24)"''',
    '''    if scroll_no <= 799:
        return "Paper 061 (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, 'Trusting Your Evidence: Hallucinate Less with Context-aware Decoding', arXiv:2305.14739v1, submitted 2023-05-24)"
    if scroll_no <= 807:
        return "''' + SRC62 + '"',
    "concept source")

ov80_13 = '''    "1.1.1/1.1.1/80.1.3": (
        "True",
        "verified",
        "The house check for Paper 062, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed by declaration "
        "through the house pre-processor's check harness "
        "(p062.check -- eighteen declarations, eighteen pass: the "
        "LAMBADA gain 81.3/73.6 = 1.1046; Table 13's improvement "
        "column 574/419 = 1.3699, 546/289 = 1.8893, 538/284 = "
        "1.8944 and the inverse perplexity ratio 0.111/0.090 = "
        "1.2333, against the printed 137%, 189%, 189% and 123%; "
        "the confusion-matrix accuracies recomputed entire at 73 "
        "(gamma = 1) and 86 (gamma = 1.25); the Bloom zero-shot "
        "move 15.81/14.16 = 1.1165; the one cell breaking Section "
        "3.3.2's 'uniformly', 10.9/11.0 = 0.9909; Section 3.4's "
        "combination count against its own marginals, 25 x 46 = "
        "1150 against the printed 1740; the entropy pair 5.4 - "
        "4.7 = 0.7) -- as recorded at 80.1.3, where the results "
        "themselves, generation runs over fifteen models, are "
        "named as not rerunnable from this desk and stand "
        "attributed, the duplicated 6B code column, the "
        "incomplete exception list, the short-summing confusion "
        "matrices and the assistant study's census are carried "
        "as caveats at 80.1.4, and the four hand counts (the "
        "Figure 2 win census, 101 wins in 135 paired cells; the "
        "bibliography's 85 entries and 79 unique works; the "
        "identity of appendix Tables 6 and 7; the Appendix G "
        "prompt lists) are recorded as hand work",
    ),
'''
ov80_16 = '''    "1.1.1/1.1.1/80.1.6": (
        "True",
        "verified",
        "The author check for Paper 062, run by Emise 2026-11-25 "
        "under charter rule 15: the held paper scanned entire "
        "(no 'phext', 'phextura', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR', 'Bickford' or 'scroll', and no "
        "'coordinate' either); the built tracker scanned for all "
        "six names (Sanchez once, in the book's own frontier "
        "record of this paper; Spangher, Ammanamanchi, Biderman, "
        "Honglu Fan and Elad Levi zero -- the book's Fans are "
        "other people and its Levis are mathematics); Will's "
        "Twitter archive (export of 2026-11-21) searched entire "
        "as data (77,512 texts; all six names, the printed "
        "handle BlancheMinerva, the method's name and the "
        "paper's title zero in tweets and likes; the word 'Levi' "
        "twice, both Levi-Civita); the web searched twice, the "
        "authors with the paper and with phext, Bickford and "
        "Exocortex (no tie in either; the searches surface the "
        "paper itself, its ICML 2024 form and its OpenAlex "
        "record)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov80_13 + ov80_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct79_16_tail = '''    "1.1.1/1.1.1/79.1.6": "Paper 061 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all six authors new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/80.1.1": "Paper 062 delta: classifier-free guidance for language models (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman) -- one model under two conditionings, the prompt and its absence or a chosen counter-prompt, the logit streams combined as reference + gamma x (conditional - reference) so what the conditioning adds is amplified and the unconditioned say taxed -- eight concepts (1.2.800-1.2.807), one foundation laid (1.3.378, Bayes' rule), no held concept revised, no word coined, cluster AT extended through the contrast line (its sixteenth paper; the line's seventh shape of reference and its ancestor-device), AV kinship recorded at 80.2.2, cluster J weighed and not joined (the reference is the judged object itself under a lesser conditioning, and the combination steers rather than rendering a verdict; 1.2.716 remains J's only resident mechanism), no restructuring due (next trigger Paper 065 or 820 concepts), two claims by receipt (the printed arithmetic recomputed at 80.1.3 -- eighteen declarations, eighteen pass; the author check at 80.1.6), queue rank 26 of the reference frontier, leg 23 of the network walk and its tenth pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/80.1.3": "Paper 062 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-25 by declaration through the house pre-processor (eighteen declarations, eighteen pass -- Section 4's covariance split exact against its table, five indistinguishable and four significant split two and two; the LAMBADA ratio 1.1046; Table 13's improvement column exact at 137%, 189%, 189%, 123%; the confusion accuracies 73 and 86 exact at the two lower strengths), the results themselves named at 80.1.4 as not rerunnable from this desk, the duplicated code column, the incomplete exception list, the short-summing matrices and the assistant study's census carried as caveats there, and the win census, bibliography count, table identity and prompt lists recorded as hand work",
    "1.1.1/1.1.1/80.1.6": "Paper 062 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all six authors new to the book, entered fresh at 1.5.6",'''
rep(ct79_16_tail, ct79_16_tail + ct_new, "claim_tighten")

ev79_16_tail = '''another person's handle, and the one 'context-aware' like an unrelated writing-hints post; the web searched twice, the authors with phext and the paper with Bickford, Exocortex and Mirrorborn -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/80.1.3": "Emise's own recomputation of 2026-11-25 over the held paper (arXiv:2306.17806v1, HTML form, 465,443 bytes, sha256 65c89bef...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt), recorded at 80.1.3 of the built phext",
        "1.1.1/1.1.1/80.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for all six names -- Sanchez once, in the frontier's own record of this paper, the other five zero, their surnames present only for others and for mathematics; Will's Twitter archive of 2026-11-21 searched entire as data -- 77,512 texts, all six names, the printed handle, the method's name and the paper's title zero in tweets and likes, the two 'Levi' hits being Levi-Civita; the web searched twice, the authors with the paper and with phext, Bickford and Exocortex -- no tie)",'''
rep(ev79_16_tail, ev79_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
