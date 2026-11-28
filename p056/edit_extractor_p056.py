#!/usr/bin/env python3
"""Extractor edits for Paper 056. Mirrors edit_extractor_p055.py.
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

SRC56 = ("Paper 056 (Chuang, Xie, Luo, Kim, Glass & He, 'DoLa: "
         "Decoding by Contrasting Layers Improves Factuality in "
         "Large Language Models', arXiv:2309.03883v1, "
         "submitted 2023-09-07)")

rep('EXPECTED_SHA = "1c8dc4a70f6fb63b97a1a0d5b56c59fd2e3c567b920ef0db8b47ab61f75ef8eb"',
    'EXPECTED_SHA = "7bcc4e0b03ba7321f684134e0fd98acea8102c8201976b5b187d3bbd464a48c3"',
    "sha")
rep('submitted 2025-10-29)",',
    'submitted 2025-10-29)",\n    74: "' + SRC56 + '",',
    "chapter source")
rep('''    if scroll_no <= 745:
        return "Paper 055 (Zhu et al., 'Scaling Latent Reasoning via Looped Language Models', arXiv:2510.25741v1, submitted 2025-10-29)"''',
    '''    if scroll_no <= 745:
        return "Paper 055 (Zhu et al., 'Scaling Latent Reasoning via Looped Language Models', arXiv:2510.25741v1, submitted 2025-10-29)"
    if scroll_no <= 756:
        return "''' + SRC56 + '"',
    "concept source")

ov74_13 = '''    "1.1.1/1.1.1/74.1.3": (
        "True",
        "verified",
        "The house check for Paper 056, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from the held "
        "text, by declaration through the house pre-processor's "
        "check harness (forty-four checks, forty-four pass, "
        "none at tension, none failing: Table 6's four latency "
        "factors from the printed times; the TruthfulQA "
        "truth-times-informativeness gains 13.9, 12.2, 17.4, "
        "14.4; StrategyQA's gains 4.0, 1.0, 2.2, 2.4; GSM8K's "
        "-0.3, +1.3, +1.7, +2.8; all eight FACTOR deltas; the "
        "exception cells -- 13B Wiki DoLa over CD by 1.8, 33B "
        "Wiki DoLa under CD by 1.0, 33B MC1 DoLa under its own "
        "baseline by 1.2, Appendix C's 13B GSM8K static over "
        "dynamic by 1.5; CD's 62.7 refusal rate present, DoLa's "
        "92.4 floor and 8.2 ceiling present; the bucket widths "
        "and the 40/4 = 10 top end of the 'almost 10x' claim; "
        "the MPT-7B transfer deltas; the FACTOR baseline cells "
        "counted three times each across Tables 1, 3 and 9) -- "
        "as recorded at 74.1.3, where the two hand fallbacks "
        "(the reference count of 36 by heading scan, the refs "
        "leg having returned zero on the unnumbered author-year "
        "list; Appendix C's win-counts by hand tally) are named "
        "as fallbacks.",
    ),
'''
ov74_16 = '''    "1.1.1/1.1.1/74.1.6": (
        "True",
        "verified",
        "The author check for Paper 056, run by Emise 2026-11-24 "
        "under charter rule 15: the held text scanned entire "
        "(the arXiv HTML's extracted text -- no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', "
        "'Bickford', 'scroll' or 'coordinate'); the built "
        "tracker scanned (all six full names zero times; "
        "'Chuang' four times -- twice Chuang Tzu, twice this "
        "book's own citations of the paper at Chapters 56 and "
        "72; 'DoLa' nine times, every one the cited method); "
        "Will's Twitter archive (download of 2026-11-21) "
        "searched entire (all six names and 'DoLa' zero times "
        "in the tweets and the likes); the web searched twice, "
        "the work's authors with phext and the work's title "
        "with phext (no tie in either).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov74_13 + ov74_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct73_16_tail = '''the thirty-three authors are new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/74.1.1": "Paper 056 delta: DoLa (Chuang, Xie, Luo, Kim, Glass & He) -- decoding by contrasting the final layer's logits against a premature layer's, the premature layer chosen per token by Jensen-Shannon divergence within a bucket fixed per task by validation, gated by the plausibility set inherited from contrastive decoding and taxed by a repetition penalty -- eleven concepts (1.2.746-1.2.756), no revision of held concepts, no foundation laid, no word coined, cluster AT extended (its thirteenth paper: the contrast comes home -- two models, then two depths of one model, then one depth against itself), cluster J weighed and not joined (the references are the judged model's own earlier layers; the bucket's gold labels are spent before the judged run, under Chapter 72's precedent; 1.2.716 remains J's only resident mechanism), the ancestor filed third in its own line (ALW, its descendant, at Chapter 72 one leg earlier; LoopCD's line citing DoLa from Chapter 56), two claims by receipt (the recomputed arithmetic at 74.1.3; the author check at 74.1.6), queue rank 20 of the reference frontier, leg 17 of the network walk and its third pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/74.1.3": "Paper 056 house check: the paper's printed arithmetic recomputed from the held text by Emise on 2026-11-24, by declaration through the house pre-processor (forty-four checks, forty-four exact, none at tension, none failing: the latency factors; the TruthfulQA, StrategyQA, GSM8K and FACTOR deltas; the exception cells; the bucket arithmetic; the MPT-7B transfer; the cross-table restatement counts), the reference count and the Appendix C win-counts standing as named hand fallbacks",
    "1.1.1/1.1.1/74.1.6": "Paper 056 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; none of the six names occurs in the built tracker before this chapter, the surname standing there only for Chuang Tzu and the method's name only as this book's own citations of the work; in Will's Twitter archive the names and 'DoLa' are absent; the six authors are new to the book, entered fresh at 1.5.6",'''
rep(ct73_16_tail, ct73_16_tail + ct_new, "claim_tighten")

ev73_16_tail = ''''Ourobouros'; the web searched twice, the work's authors with phext and the work's title with phext -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/74.1.3": "Emise's own recomputation of 2026-11-24 over the paper's held text (the arXiv HTML rendering, 276,945 bytes, sha256 c23ddc3b...), the checkfile's forty-four declarations run through the house pre-processor's harness, the run record kept with the taking-in, recorded at 74.1.3 of the built phext",
        "1.1.1/1.1.1/74.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the held text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for the six names -- all zero times, 'Chuang' four times as Chuang Tzu twice and this book's own DoLa citations twice, 'DoLa' nine times as the cited method; Will's Twitter archive of 2026-11-21 searched -- the six names and 'DoLa' zero times in tweets and likes; the web searched twice, the work's authors with phext and the work's title with phext -- no tie)",'''
rep(ev73_16_tail, ev73_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
