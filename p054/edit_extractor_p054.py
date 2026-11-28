#!/usr/bin/env python3
"""Extractor edits for Paper 054. Mirrors edit_extractor_p053.py.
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

SRC54 = ("Paper 054 (Zhou, Zhou, Zhang, Li & Zhang, 'ALW: "
         "Adaptive Layer-Wise contrastive decoding enhancing "
         "reasoning ability in Large Language Models', Findings "
         "of ACL 2025, pages 8506-8524)")

rep('EXPECTED_SHA = "26a3e444b545c6f09a5bd3df2cce608562deed50b4f22c64468d1d676e7afb46"',
    'EXPECTED_SHA = "b8495663b06f4fb1b9016f5c80699b3e1fa299903edb2ba5c379c978a6e6f4d0"',
    "sha")
rep('submitted 2025-05-14)",',
    'submitted 2025-05-14)",\n    72: "' + SRC54 + '",',
    "chapter source")
rep('''    if scroll_no <= 721:
        return "Paper 053 (Qwen Team, 'Qwen3 Technical Report', arXiv:2505.09388v1, submitted 2025-05-14)"''',
    '''    if scroll_no <= 721:
        return "Paper 053 (Qwen Team, 'Qwen3 Technical Report', arXiv:2505.09388v1, submitted 2025-05-14)"
    if scroll_no <= 732:
        return "''' + SRC54 + '"',
    "concept source")

ov72_13 = '''    "1.1.1/1.1.1/72.1.3": (
        "True",
        "verified",
        "The house check for Paper 054, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from the held "
        "text, by declaration through the house pre-processor's "
        "check harness (forty checks, thirty-eight pass, two at "
        "the rounding grain, none failing: Table 1's eighteen "
        "row averages as means of their eight cells, one at the "
        "grain; the headline gains -- 6.5 on 13.6 a ratio of "
        "0.478, the abstract's 48%; 9.1 on 32.6, 0.279, the "
        "text's 28%; 4.5 on 50.8, 0.089, the text's 9%; the 65B "
        "BBH rise exactly 5.2; the latency ratios from Figure "
        "4's printed milliseconds, 1.068, 1.096 and 1.369; Table "
        "9's error proportions summing to 86.4 and 79.5; the "
        "delta annotations of Tables 3, 6 and 8 recomputed from "
        "their cells, fifteen of fifteen; Table 4's transfer "
        "ratio 0.969, the text's 96%; Appendix K's two prose "
        "averages from Table 14's cells; the small counts -- "
        "thirty-three early exits, eighteen classes, nineteen "
        "pages, the predictor at a sixty-fourth of the 7B "
        "model; Table 11's distribution summing to 14,307 with "
        "the no-contrast count the text's 5,621) -- as recorded "
        "at 72.1.3.",
    ),
'''
ov72_16 = '''    "1.1.1/1.1.1/72.1.6": (
        "True",
        "verified",
        "The author check for Paper 054, run by Emise 2026-11-24 "
        "under charter rule 15: the held text scanned entire "
        "(the proceedings PDF's text -- no 'phext', 'phextura', "
        "'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', "
        "'scroll' or 'coordinate'); the built tracker scanned "
        "('Yuechi Zhou', 'Chuyue Zhou', 'Jianxin Zhang', 'Juntao "
        "Li' and 'Min Zhang' zero times; no standing entry to "
        "update, all five entered fresh at 1.5.6; the book's "
        "Zhangs checked by full name, Jianxin Ma and Jianxin "
        "Yang of Paper 053's contributor list kept apart); "
        "Will's Twitter archive (download of 2026-11-21) searched "
        "entire ('Yuechi', 'Chuyue', 'Juntao', 'yczhou' and "
        "'Soochow' zero times; 'ALW' once in the tweets and once "
        "in the likes, inside 'ALWAYS' both times); the web "
        "searched twice, the authors and their institution with "
        "phext and the work's title with phext (no tie in "
        "either).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov72_13 + ov72_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct71_16_tail = '''entered as its fifth",'''
ct_new = '''
    "1.1.1/1.1.1/72.1.1": "Paper 054 delta: ALW (Zhou, Zhou, Zhang, Li & Zhang) -- adaptive layer-wise contrastive decoding: the final layer's readout contrasted with an early layer's through the shared output head, the contrasted layer chosen per input by a lightweight predictor over labels a gold-scored search supplied -- eleven concepts (1.2.722-1.2.732), no revision of held concepts, no foundation laid, no word coined, cluster AT extended (its eleventh paper: the trajectory as its own reference, along depth in a single forward pass rather than along a recurrence), cluster J weighed and not joined (the contrast's reference is the judged network's own shallow readout, inside the judged object; the gold answers the quantification strategy consults are spent at labelling time, not inside the judged computation; 1.2.716 remains J's only resident mechanism), no restructuring pass due (732 canonical concepts, short of the 740 line set at Pass #33; next due Paper 057 or 740), two claims by receipt (the recomputed arithmetic at 72.1.3; the author check at 72.1.6), queue rank 18 of the reference frontier, leg 15 of the network walk and its first pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/72.1.3": "Paper 054 house check: the paper's printed arithmetic recomputed from the held text by Emise on 2026-11-24, by declaration through the house pre-processor (forty checks, thirty-eight pass, two at the rounding grain, none failing: Table 1's eighteen row averages; the headline gains 48%, 28% and 9% and the exact 5.2-point BBH rise; the latency ratios 1.068, 1.096 and 1.369 from Figure 4's milliseconds; Table 9's error sums; fifteen ablation deltas across Tables 3, 6 and 8; Table 4's 96% transfer ratio; Appendix K's two prose averages; the small counts)",
    "1.1.1/1.1.1/72.1.6": "Paper 054 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the five names occur nowhere in the built tracker before this chapter and not at all in Will's Twitter archive, the string 'ALW' standing there only inside 'ALWAYS'; the five authors are new to the book, entered fresh at 1.5.6",'''
rep(ct71_16_tail, ct71_16_tail + ct_new, "claim_tighten")

ev71_16_tail = '''the Exocortex -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/72.1.3": "Emise's own recomputation of 2026-11-24 over the paper's held text (the ACL Anthology PDF, 1,294,842 bytes, sha256 9a53b507...), the checkfile's forty declarations run through the house pre-processor's harness, the run record kept with the taking-in, recorded at 72.1.3 of the built phext",
        "1.1.1/1.1.1/72.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the held text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for the five names -- zero occurrences; Will's Twitter archive of 2026-11-21 searched -- the five names, the handle and the institution zero times, 'ALW' twice inside 'ALWAYS'; the web searched twice, the authors and Soochow with phext and the work's title with phext -- no tie)",'''
rep(ev71_16_tail, ev71_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
