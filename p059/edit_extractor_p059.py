#!/usr/bin/env python3
"""Extractor edits for Paper 059. Mirrors edit_extractor_p058.py.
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

SRC59 = ("Paper 059 (Karras, Aittala, Kynkäänniemi, Lehtinen, "
         "Aila & Laine, 'Guiding a Diffusion Model with a Bad "
         "Version of Itself', arXiv:2406.02507v3, "
         "submitted 2024-06-04)")

rep('EXPECTED_SHA = "bcdefb07cf317e32352a7664109a6cb200cd07c717b5052a53bc36bacca22442"',
    'EXPECTED_SHA = "9f228b4e6be813593ac511e4c2f0d62eba819c109fc1f050e8b2d30f3a114bd0"',
    "sha")
rep('last modified 2025-01-26)",',
    'last modified 2025-01-26)",\n    77: "' + SRC59 + '",',
    "chapter source")
rep('''    if scroll_no <= 775:
        return "Paper 058 (HuggingFaceH4, 'AIME 2024', huggingface.co/datasets/HuggingFaceH4/aime_2024, repo HEAD 2fe88a2f1091d5048c0f36abc874fb997b3dd99a, last modified 2025-01-26)"''',
    '''    if scroll_no <= 775:
        return "Paper 058 (HuggingFaceH4, 'AIME 2024', huggingface.co/datasets/HuggingFaceH4/aime_2024, repo HEAD 2fe88a2f1091d5048c0f36abc874fb997b3dd99a, last modified 2025-01-26)"
    if scroll_no <= 783:
        return "''' + SRC59 + '"',
    "concept source")

ov77_13 = '''    "1.1.1/1.1.1/77.1.3": (
        "True",
        "verified",
        "The house check for Paper 059, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed by declaration "
        "through the house pre-processor's check harness "
        "(p059.check -- twenty-seven declarations, twenty-seven "
        "pass: Table 1's guidance ladder and ablation costs on "
        "ImageNet-512, the EDM2-XXL records, the unconditional "
        "line, the ImageNet-64 records; Section 4's synthetic-"
        "degradation recovery; Appendix C's toy census, 127 x 8 "
        "= 1,016 and 1,016 x 2 = 2,032; Algorithm 1's snapshot "
        "ratio, 134,217 of 2,147,483 = T/16; Appendix B.1's "
        "energy bookkeeping, 30,000 evaluations at 2-5 kWh "
        "closing exactly on the stated 60-150 MWh; the +11% "
        "added training cost recomputed as 1/(2.7 x 3.5) = "
        "0.1058) -- as recorded at 77.1.3, where the scores "
        "themselves, generations of 50,000 images, are named as "
        "not rerunnable from this desk and stand attributed",
    ),
'''
ov77_16 = '''    "1.1.1/1.1.1/77.1.6": (
        "True",
        "verified",
        "The author check for Paper 059, run by Emise 2026-11-25 "
        "under charter rule 15: the held paper scanned entire "
        "(no 'phext', 'phextura', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR', 'Bickford' or 'scroll'; 'coordinate' "
        "once, the ordinary geometry of Appendix C); the built "
        "tracker scanned for all six surnames (zero occurrences "
        "each; 'autoguidance' once, in Paper 038's concept "
        "1.2.525; 'EDM2' zero); Will's Twitter archive (export "
        "of 2026-11-21) searched entire (four surnames and "
        "'autoguidance' zero in tweets and likes; 'Aila' and "
        "'Laine' zero at word boundary, their raw counts being "
        "substrings of other words; Jaakko Lehtinen's handle "
        "once, in Will's tweet of 2017-10-28 linking Lehtinen's "
        "face-morphing demo post -- exposure to his graphics "
        "work, not contact); the web searched twice, the "
        "authors with phext and the authors with Bickford, "
        "Exocortex and Mirrorborn (no tie in either; the one "
        "Bickford surfaced is Douglas Bickford, a different "
        "person)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov77_13 + ov77_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct76_16_tail = '''the sixth in the book",'''
ct_new = '''
    "1.1.1/1.1.1/77.1.1": "Paper 059 delta: autoguidance (Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine) -- a diffusion sampler guided by a degraded twin of the main model: same task, conditioning and data, reduced capacity and/or training, the pair's difference amplified and spent at every step of the denoising trajectory -- eight concepts (1.2.776-1.2.783), no revision of held concepts, no foundation laid, no word coined, cluster AV extended (its second paper, and its first from outside latent reasoning: the trajectory steered, where the founding member's formed unsteered), cluster J weighed on the steering/verdict distinction and not joined (the twin renders no verdict -- the difference is a vector field, not a score; it cannot be thresholded, ranks nothing, accepts and rejects nothing; 1.2.716 remains J's only resident mechanism), Restructuring Pass #36 run in-pass (783 concepts crossing the 780 line; five merges weighed, all held apart), two claims by receipt (the printed arithmetic recomputed entire at 77.1.3 -- twenty-seven declarations, twenty-seven exact; the author check at 77.1.6), queue rank 23 of the reference frontier, leg 20 of the network walk and its seventh pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/77.1.3": "Paper 059 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-25 by declaration through the house pre-processor (twenty-seven declarations, twenty-seven pass -- Table 1's deltas, ablation costs and records on both ImageNet resolutions and the unconditional line; the synthetic-degradation recovery of Section 4; the toy census of Appendix C; Algorithm 1's T/16 snapshot ratio; Appendix B.1's energy bookkeeping closing exactly on 60-150 MWh; the +11% cost recomputed), the scores themselves named at 77.1.4 as search optima and not rerunnable from this desk",
    "1.1.1/1.1.1/77.1.6": "Paper 059 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; no surname of the six occurs in the built tracker before this chapter; the archive holds one exposure -- Will's 2017 tweet linking Jaakko Lehtinen's demo post -- recorded as exposure, not contact; all six authors are new to the book, entered fresh at 1.5.6",'''
rep(ct76_16_tail, ct76_16_tail + ct_new, "claim_tighten")

ev76_16_tail = '''the one Bickford being Douglas Bickford)",'''
ev_new = '''
        "1.1.1/1.1.1/77.1.3": "Emise's own recomputation of 2026-11-25 over the held paper (arXiv:2406.02507v3, HTML form, 493,660 bytes, sha256 e7fc0461...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt), recorded at 77.1.3 of the built phext",
        "1.1.1/1.1.1/77.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's, the one 'coordinate' being the toy example's coordinate system; the built tracker scanned for all six surnames -- zero each -- and for 'autoguidance' -- once, at 1.2.525; Will's Twitter archive of 2026-11-21 searched entire -- four surnames and the method's name zero, 'Aila' and 'Laine' zero at word boundary, Lehtinen's handle once in a tweet of 2017-10-28; the web searched twice, the authors with phext and with Bickford, Exocortex and Mirrorborn -- no tie, the one Bickford being Douglas Bickford)",'''
rep(ev76_16_tail, ev76_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
