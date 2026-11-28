#!/usr/bin/env python3
"""Extractor edits for Paper 068. Mirrors edit_extractor_p067.py.
EXPECTED_SHA is the Phase A build; after the section-4 regen
and rebuild it is re-pointed at the final sha and the extractor
re-run (the standing flow). The registry-accuracy proof leg is
the TLUF solver (check + preserve), Lean being exiled by
Will's ruling of 2026-11-24. No version-shaped tokens stand in
any evidence string (the leg-26 caution)."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

SRC68 = ("Paper 068 (Ho & Salimans, 'Classifier-Free Diffusion "
         "Guidance', arXiv:2207.12598v1, submitted 2022-07-26)")

rep('EXPECTED_SHA = "1bd4b5ff873b09878ff38fffe8dea1e8155b2a4bbb7317dfb6aa994772843f55"',
    'EXPECTED_SHA = "925e7fb9a784560683dfcc5b488cce4d4087c564a7385d0399b2368273f65854"',
    "sha")
rep('''    85: "Paper 067 (Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer & Mike Lewis, 'Contrastive Decoding: Open-ended Text Generation as Optimization', arXiv:2210.15097v2, submitted 2022-10-27)",''',
    '''    85: "Paper 067 (Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer & Mike Lewis, 'Contrastive Decoding: Open-ended Text Generation as Optimization', arXiv:2210.15097v2, submitted 2022-10-27)",
    86: "''' + SRC68 + '",',
    "chapter source")
rep('''    if scroll_no <= 843:
        return "Paper 067 (Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer & Mike Lewis, 'Contrastive Decoding: Open-ended Text Generation as Optimization', arXiv:2210.15097v2, submitted 2022-10-27)"''',
    '''    if scroll_no <= 843:
        return "Paper 067 (Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer & Mike Lewis, 'Contrastive Decoding: Open-ended Text Generation as Optimization', arXiv:2210.15097v2, submitted 2022-10-27)"
    if scroll_no <= 848:
        return "''' + SRC68 + '"',
    "concept source")

ov86_13 = '''    "1.1.1/1.1.1/86.1.3": (
        "True",
        "verified",
        "The house check for Paper 068, run by Emise 2026-11-25: "
        "the work's internal arithmetic recomputed against the "
        "held text and its extracted tables -- by declaration "
        "through the house pre-processor's check harness "
        "(p068.check -- six declarations, six pass: the two "
        "results tables' shapes in the extraction, eighteen "
        "and twenty-one rows, and four named-cell standings) "
        "-- and by hand (verify_tables.py: Inception score "
        "strictly increasing in all six columns of the two "
        "tables; the FID minima located per column -- 0.1 in "
        "all three columns of the 64 by 64 table, 0.3 at 256 "
        "and 1024 steps and 0.4 at 128 steps on the 128 by "
        "128; the w = 4.0 comparison against BigGAN-deep at "
        "its best-IS truncation won on both metrics at every "
        "step count; the six appendix figure captions "
        "identical to the tables' cells; the p_uncond = 0.5 "
        "frontier dominated entire under the envelope "
        "reading, its Inception score the lowest in every "
        "cell; the 256-step and 1024-step FID curves within "
        "0.21 over the fourteen strengths; the section 3.1 "
        "identity exact as distributions to 2.2e-16 over two "
        "thousand draws, and the guided combination's "
        "log-space identity to 7.1e-15) -- as recorded at "
        "86.1.3, where no model was run from this desk and "
        "every generation score stands attributed, the "
        "summary sentence that inverts the tables' FID "
        "behaviour, the step-count-dependent ADM-G comparison "
        "and Figure 5's legend carried as caveats at 86.1.4, "
        "and the hand work recorded as hand work",
    ),
'''
ov86_16 = '''    "1.1.1/1.1.1/86.1.6": (
        "True",
        "verified",
        "The author check for Paper 068, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (45,078 characters; no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', "
        "'SBOR' or 'Bickford'; 'scroll' and 'coordinate' zero "
        "times each); the built tracker scanned for both "
        "names (the full names zero each -- the surname Ho a "
        "crowd of 497 substring standings, other people's "
        "names and parts of words entire, and 'Salimans' five "
        "times, every one the byline of this queued work in "
        "the book's own prose about it); Will's Twitter "
        "archive (export of 2026-11-21) searched entire as "
        "data ('Tim Salimans' and the phrase 'classifier-free "
        "guidance' zero; the single 'Jonathan Ho' a user "
        "mention of Jonathan Howard, a different person); "
        "the web searched twice, the authors with the work "
        "and with phext, Bickford and Exocortex (no tie in "
        "either; the first surfaces the paper, its arXiv "
        "record and its teaching afterlife)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov86_13 + ov86_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct85_16_tail = '''    "1.1.1/1.1.1/85.1.6": "Paper 067 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; six authors new to the book, entered fresh at 1.5.6; Zettlemoyer and Lewis returning, their vectors updated not redrawn",'''
ct_new = '''
    "1.1.1/1.1.1/86.1.1": "Paper 068 delta: classifier-free guidance in its founding diffusion construction (Ho & Salimans) -- one network trained as conditional and unconditional together by conditioning dropout, sampled by combining the two score estimates with the unconditional subtracted -- five concepts (1.2.844-1.2.848), one foundation laid (1.3.380, the score), two held concepts revised (1.2.800, the device restated in its founding construction with the language-model construction as its port and the strength's shifted zero recorded; 1.2.801, the implicit classifier's identity qualified to exact scores under the founding paper's missing-potential warning; both dated and sourced at the scrolls), no word coined, cluster AV extended (its third paper; the founding text of the device its second resident spends), AT kinship recorded at 86.2.2 as the mirror of Chapter 80's filing, cluster J weighed and not joined (the reference is the judged object itself under its null conditioning, and the combination steers the trajectory rather than rendering a verdict -- on the founding paper's own testimony no classifier's verdict at all; the weighing testifies on Q288 as narrowed at Chapters 84 and 85; 1.2.716 remains J's only resident mechanism), no restructuring due (next trigger Paper 075 or 860 concepts), two claims by receipt (the house check at 86.1.3 -- six declarations, six pass, and thirty-six hand checks; the author check at 86.1.6), queue rank 32 of the reference frontier, leg 29 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/86.1.3": "Paper 068 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text and its extracted tables (six declarations through the house pre-processor, six pass -- the two results tables' shapes and named cells standing; and thirty-six hand checks -- Inception score monotone in all six columns, the FID minima located, the appendix captions identical to the cells, the section 3.1 identity exact, the p_uncond frontier dominated entire -- with seven lines the check working as designed against the work's prose: the FID summary sentence failing in all six columns and the ADM-G comparison failing at the speed-fair step count), no model run from this desk, the generation scores attributed",
    "1.1.1/1.1.1/86.1.6": "Paper 068 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; both authors new to the book, entered fresh at 1.5.6",'''
rep(ct85_16_tail, ct85_16_tail + ct_new, "claim_tighten")

ev85_tail = '''the built tracker scanned for all eight names -- the six new authors zero each, the surnames crowds of other people and bylines entire, Zettlemoyer and Lewis returning; Will's Twitter archive of 2026-11-21 searched entire as data -- all eight names and the phrase 'contrastive decoding' zero; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/86.1.3": "Emise's own recomputation of 2026-11-25 over the held text (254,295 bytes of HTML, sha256 6d3ece883...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 86.1.3 of the built phext",
        "1.1.1/1.1.1/86.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for both names -- the full names zero each, the surname Ho a crowd of other people and word-parts, 'Salimans' five times as this work's byline in the book's own prose; Will's Twitter archive of 2026-11-21 searched entire as data -- 'Tim Salimans' and 'classifier-free guidance' zero, the single 'Jonathan Ho' a mention of Jonathan Howard, a different person; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(ev85_tail, ev85_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
