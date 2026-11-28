#!/usr/bin/env python3
"""Extractor edits for Paper 049. Mirrors edit_extractor_p048.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha. The registry-accuracy proof leg is
the TLUF solver (check + preserve), Lean being exiled by Will's
ruling of 2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "676c880a3b335ca372959db9eec547eb2334a86da73fa69cc0177b3536e4eb26"',
    'EXPECTED_SHA = "6e61cb45212dfe774d5f157c4ab2dbd03d9253eaf3720ca66be26e1415764259"',
    "sha")
rep('    66: "arXiv:2502.05171",',
    '    66: "arXiv:2502.05171",\n    67: "arXiv:2505.16782",',
    "chapter source")
rep('''    if scroll_no <= 658:
        return "arXiv:2502.05171"''',
    '''    if scroll_no <= 658:
        return "arXiv:2502.05171"
    if scroll_no <= 670:
        return "arXiv:2505.16782"''',
    "concept source")

ov67_13 = '''    "1.1.1/1.1.1/67.1.3": (
        "True",
        "verified",
        "The house check for Paper 049, run by Emise 2026-11-24: "
        "the survey's printed structure recomputed from its "
        "held v1 text by script (thirty-six checks, all exact "
        "-- four perspectives; two token types, discrete and "
        "continuous; two generation kinds, intrinsic and "
        "auxiliary; two mechanism forms, structural and "
        "representational; three analysis subsections; three "
        "challenges in Section 7.1 matching the introduction's "
        "numbered triad; five future directions; contributions "
        "threefold as printed; the bibliography at 98 entries; "
        "cross-identities exact against the book's held texts "
        "-- Geiping et al. 2025 at arXiv:2502.05171, Hao et "
        "al.'s Coconut at arXiv:2412.06769, Shen et al.'s CODI "
        "at arXiv:2502.21074, Cheng and Van Durme's CCoT at "
        "arXiv:2412.13171, Yu et al.'s RELAY at "
        "arXiv:2502.08482; the latest cited identifier "
        "2505.11484 inside the v1 submission month -- the "
        "script's three first-run failures being its own "
        "asserted terms, corrected against the held text "
        "before filing and kept in the run record) -- as "
        "recorded at 67.1.3.",
    ),
'''
ov67_16 = '''    "1.1.1/1.1.1/67.1.6": (
        "True",
        "verified",
        "The author check for Paper 049, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and scanned (no 'phext', 'scroll', 'Exocortex', "
        "'Mirrorborn', 'CYOA', 'SBOR', 'Bickford'); its "
        "references read with it (the latent-reasoning "
        "families the book already holds, in their public "
        "forms); the built tracker scanned for all ten authors "
        "(no full name occurring; the surnames standing for "
        "other people throughout; Wei Zhang occurring as Paper "
        "042's author, a different person from the survey's "
        "Wei Zhang at the Eastern Institute of Technology; "
        "Shen occurring as Zhenyi Shen of CODI, a different "
        "person from Xiaoyu Shen); the web searched for the "
        "work with phext and for the corresponding and senior "
        "authors with phext, Exocortex and Mirrorborn (the "
        "paper's own listings and unrelated material only; the "
        "one 'exocortex' return Brookhaven National "
        "Laboratory's unrelated usage); Will's Twitter archive "
        "(download of 2026-11-21) searched for all ten names, "
        "the work's title, its identifier and its repository's "
        "name (no hit in tweets, likes, followers, following, "
        "messages or headers); and the construction compared "
        "against the dated record of Will's work (a survey "
        "taxonomy descending from the field's own literature "
        "-- no term, frame, or construction of Will's is used, "
        "with or without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov67_13 + ov67_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct66_16_tail = '''the book's Jain is Saksham Jain, a different person",'''
ct_new = '''
    "1.1.1/1.1.1/67.1.1": "Paper 049 delta: the latent-CoT survey -- the field surveyed whole (Chen et al., arXiv:2505.16782) -- twelve concepts (1.2.659-1.2.670), no revision of held concepts, cluster AW founded (its first paper; the walk's first survey, filed after most of the territory it maps), no foundation, one word coined (de-linguistified, 1.3.373), the J crossing condition of 62.2.2 weighed at 67.2.2 and not crossed (the survey has no mechanism; its analysis wing's verdict-readers sort on the condition's two sides, and its evaluation gap states the condition's want at field scale), Restructuring Pass #30 fired in-pass (670 canonical concepts, across the 660 line set at Pass #29; next due Paper 057 or 680), two claims by receipt (the house recomputation of the survey's printed structure at 67.1.3; the author check at 67.1.6), a network taking-in (rank 14 of the reference frontier; the queue record carried identifier, title and full byline, and the held text agrees exactly), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/67.1.3": "Paper 049 house check: the survey's printed structure recomputed by Emise on 2026-11-24 (thirty-six scripted checks, all exact as recomputed: the four perspectives, the two token types, the two generation kinds, the two mechanism forms, the three analysis subsections, the two challenge triads, the five future directions, the threefold contributions; the 98-entry bibliography; five cross-identities against the book's held texts exact; no cited work postdating the v1 month; the script's three first-run failures were its own expectations, corrected against the held text before filing)",
    "1.1.1/1.1.1/67.1.6": "Paper 049 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the ten authors, the work, or its repository; the book's Wei Zhang is Paper 042's, a different person, and its Shen is Zhenyi Shen, both recorded apart",'''
rep(ct66_16_tail, ct66_16_tail + ct_new, "claim_tighten")

ev66_16_tail = '''for Huginn, and for the work -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/67.1.3": "Emise's own recomputation of 2026-11-24 over the paper's held v1 text and HTML (the taxonomy's printed structure across Sections 1-8; the bibliography census; the cross-identities against the book's held texts), the check script and its run record kept with the taking-in, recorded at 67.1.3 of the built phext",
        "1.1.1/1.1.1/67.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2505.16782v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the built tracker scanned for all ten authors -- no full name occurring, Wei Zhang's occurrences all Paper 042's author, Shen's all Zhenyi Shen; the web searched for the work with phext and for the corresponding and senior authors with phext, Exocortex and Mirrorborn; Will's Twitter archive of 2026-11-21 searched for all ten names, the work, its identifier and its repository -- no author found)",'''
rep(ev66_16_tail, ev66_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
