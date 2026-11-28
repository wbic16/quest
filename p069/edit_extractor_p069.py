#!/usr/bin/env python3
"""Extractor edits for Paper 069. Mirrors edit_extractor_p068.py.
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

SRC69 = ("Paper 069 (Ting Chen, Ruixiang Zhang & Geoffrey Hinton, "
         "'Analog Bits: Generating Discrete Data using Diffusion "
         "Models with Self-Conditioning', arXiv:2208.04202v2, "
         "submitted 2022-08-08)")

rep('EXPECTED_SHA = "65f3ec89f4dbe4f10c929681e80c0c5489e07c6c8c7f8f2a6084a74f25455224"',
    'EXPECTED_SHA = "ea3128b7bb7bfb6fbcd337c6a0d02e748f56c105930323d448fc14bb61360ce7"',
    "sha")
rep('''    86: "Paper 068 (Ho & Salimans, 'Classifier-Free Diffusion Guidance', arXiv:2207.12598v1, submitted 2022-07-26)",''',
    '''    86: "Paper 068 (Ho & Salimans, 'Classifier-Free Diffusion Guidance', arXiv:2207.12598v1, submitted 2022-07-26)",
    87: "''' + SRC69 + '\",',
    "chapter source")
rep('''    if scroll_no <= 848:
        return "Paper 068 (Ho & Salimans, 'Classifier-Free Diffusion Guidance', arXiv:2207.12598v1, submitted 2022-07-26)"''',
    '''    if scroll_no <= 848:
        return "Paper 068 (Ho & Salimans, 'Classifier-Free Diffusion Guidance', arXiv:2207.12598v1, submitted 2022-07-26)"
    if scroll_no <= 853:
        return "''' + SRC69 + '\"',
    "concept source")

ov87_13 = '''    "1.1.1/1.1.1/87.1.3": (
        "True",
        "verified",
        "The house check for Paper 069, run by Emise 2026-11-25: "
        "the work's internal arithmetic recomputed against the "
        "held text and its extracted tables -- by declaration "
        "through the house pre-processor's check harness "
        "(p069.check -- thirteen declarations, thirteen pass: "
        "the eight results tables' shapes in the extraction, "
        "fifteen, three, six, six, five, nine, five and four "
        "rows, and five named-cell standings in the two tables "
        "whose cells the arm keeps) -- and by hand "
        "(verify_tables.py: the token arithmetic exact -- "
        "3072 analog bits for CIFAR-10, 12288 for ImageNet "
        "64 by 64, fifteen bits a token and 960 for the "
        "captioning sequences; the categorical section of "
        "Table 1 swept entire by the 6.93 model; the "
        "conditional uint8 score beating the continuous "
        "reproduction; Table 2's prose order exact; the "
        "captioning competitiveness measured -- BLEU-4 and "
        "ROUGE-L won at twenty steps, CIDEr never reached; "
        "Table 4's zero offset the worst cell of every row "
        "with gains of 13.7 to 17.0; Table 6's loss "
        "sensitivity recomputed; self-conditioning improving "
        "all four cells of Table 8; Table 9's default row "
        "identical to Table 2 and Figure 11's captions "
        "identical entire; the cosine schedule's endpoints "
        "and monotonicity verified; the DDIM step of "
        "Algorithm 4 round-tripping the forward noising to "
        "4.4e-16 over two thousand draws; the self-guidance "
        "combination algebraically the classifier-free form) "
        "-- as recorded at 87.1.3, where no model was run "
        "from this desk and every generation score stands "
        "attributed, the Figure 10 caption disagreements, "
        "the unstated captioning operating point, the "
        "best-over-sweep headline row and the abstract's "
        "ImageNet leg carried as caveats at 87.1.4, and the "
        "hand work recorded as hand work",
    ),
'''
ov87_16 = '''    "1.1.1/1.1.1/87.1.6": (
        "True",
        "verified",
        "The author check for Paper 069, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (67,596 characters; no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', "
        "'SBOR' or 'Bickford'; 'scroll' and 'coordinate' zero "
        "times each); the built tracker scanned for all three "
        "names ('Ting Chen' and 'Geoffrey Hinton' zero each -- "
        "the surnames Chen and Zhang crowds of other people "
        "and bibliography bylines entire -- and 'Ruixiang "
        "Zhang' five times, every one Paper 038's own record: "
        "Zhang a returning researcher of the book, checked "
        "again in full, his vector updated not redrawn); "
        "Will's Twitter archive (export of 2026-11-21) "
        "searched entire as data (neither new name and none "
        "of the work's phrases; 'Geoffrey Hinton' four times, "
        "every one quoted news of the Nobel coverage); the "
        "web searched twice, the authors with the work and "
        "with phext, Bickford and Exocortex (no tie in "
        "either; the first surfaces the paper, its arXiv "
        "record and its teaching afterlife)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov87_13 + ov87_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct86_16_tail = '''    "1.1.1/1.1.1/86.1.6": "Paper 068 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; both authors new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/87.1.1": "Paper 069 delta: analog bits (Chen, Zhang & Hinton) -- discrete data spelled in bits, the bits cast to real numbers and modeled by an unchanged continuous diffusion, read back by a threshold at the end; the denoiser given its own previous estimate as an input and the sampler's clock split from the state's -- five concepts (1.2.849-1.2.853), one foundation laid (1.3.381, the bit), no held concept revised, no word coined, cluster AV extended (its fourth paper; the trajectory loaded with discrete cargo and given a memory), AT kinship recorded at 87.2.2 for the appendix's self-guidance device only, cluster J weighed and not joined (the conditioning signal is the judged object's own previous estimate, inside the object along the time dimension, spent as steering; the work's one threshold reads the finished sample rather than judging it, and stands after the computation; the weighing testifies on Q288 as narrowed at Chapters 84 and 85; 1.2.716 remains J's only resident mechanism), no restructuring due (next trigger Paper 075 or 860 concepts), two claims by receipt (the house check at 87.1.3 -- thirteen declarations, thirteen pass, and forty-two hand checks; the author check at 87.1.6), queue rank 33 of the reference frontier, leg 30 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/87.1.3": "Paper 069 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text and its extracted tables (thirteen declarations through the house pre-processor, thirteen pass -- the eight results tables' shapes standing and the named cells of the two tables the arm keeps; and forty-two hand checks -- the token arithmetic exact, the categorical section swept entire, the captioning competitiveness measured, the offset gains recomputed, the schedule and the DDIM step exact, the inversion strict in the printed cells -- with four lines the check working as designed against the work's own pages: two of Figure 10's caption scores against Table 1 and Table 3's two step rows against Table 4's maxima), no model run from this desk, the generation scores attributed",
    "1.1.1/1.1.1/87.1.6": "Paper 069 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; Chen and Hinton new to the book, entered fresh at 1.5.6; Zhang returning from Paper 038, his vector updated not redrawn",'''
rep(ct86_16_tail, ct86_16_tail + ct_new, "claim_tighten")

ev86_tail = '''the single 'Jonathan Ho' a mention of Jonathan Howard, a different person; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/87.1.3": "Emise's own recomputation of 2026-11-25 over the held text (397,821 bytes of HTML, sha256 c4b1763c6...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 87.1.3 of the built phext",
        "1.1.1/1.1.1/87.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all three names -- 'Ting Chen' and 'Geoffrey Hinton' zero each, the surnames Chen and Zhang crowds of other people and bylines, 'Ruixiang Zhang' five times as Paper 038's own record; Will's Twitter archive of 2026-11-21 searched entire as data -- neither new name and none of the work's phrases, 'Geoffrey Hinton' four times in quoted Nobel coverage; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(ev86_tail, ev86_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
