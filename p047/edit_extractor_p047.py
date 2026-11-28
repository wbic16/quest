#!/usr/bin/env python3
"""Extractor edits for Paper 047. Mirrors edit_extractor_p045.py.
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

rep('EXPECTED_SHA = "53911d86601c9566521a0401b1e77134395db05e20c33a2cb727b63a3d7c6462"',
    'EXPECTED_SHA = "9d44bd9efc38ad8ab9a67b0acd994cd2ea9e8bcc1b66b75a9728ec73a22b4186"',
    "sha")
rep('    64: "arXiv:2602.10229",',
    '    64: "arXiv:2602.10229",\n    65: "arXiv:2602.10520",',
    "chapter source")
rep('''    if scroll_no <= 634:
        return "arXiv:2602.10229"''',
    '''    if scroll_no <= 634:
        return "arXiv:2602.10229"
    if scroll_no <= 646:
        return "arXiv:2602.10520"''',
    "concept source")

ov65_13 = '''    "1.1.1/1.1.1/65.1.3": (
        "True",
        "verified",
        "The house check for Paper 047, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables by script (eighty checks, seventy-six "
        "exact -- all sixteen of Table 2's row averages; every "
        "printed RLTT-over-GRPO gain, the abstract's +14.4, "
        "+16.6 and +10.0, Section 5.2's +34.3, the "
        "introduction's +18.8 and +6.6 averages, Section 5.3's "
        "+0.7, +3.5, +18.7 and +3.3, GPQA's 1.95 ratio; Table "
        "3's 2048 column identical to Table 2's MATH-500 "
        "column; Table 5's exit-probability row identical to "
        "Table 2's RLTT row; Table 9's four-loop column "
        "identical to Table 2 with twelve of thirteen stated "
        "deltas exact; Table 10's GSNR directions as read; "
        "Table 1's GRPO row reconciling and its 0.90 relative "
        "cost exact; Table 6's steps and rollouts consistent; "
        "Appendix A.9's exhibited computations exact -- the "
        "script's four failures all print-or-summary class: "
        "Appendix A.6's prose delta +14.4 against its own "
        "table's 15.0, Table 1's RLTT row not reconciling "
        "(21.1 minutes over 140 steps is 49.23 hours against "
        "the printed 49.05), the '10.0% reduction' headline "
        "matching neither its totals' 9.87% nor its means' "
        "9.44%, and Appendix A.3's variation-small-relative "
        "claim failing on MBPP, where the weighting spread 5.5 "
        "exceeds the RLTT-GRPO gap 3.3 -- recorded as caveats "
        "at 65.1.4) -- as recorded at 65.1.3.",
    ),
'''
ov65_16 = '''    "1.1.1/1.1.1/65.1.6": (
        "True",
        "verified",
        "The author check for Paper 047, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and scanned (no 'phext', 'scroll', 'Exocortex', "
        "'Mirrorborn', 'CYOA', 'SBOR', 'Bickford'); its "
        "references read with it (the latent-reasoning surveys, "
        "the Ouro and Huginn lines, the process-reward "
        "literature); the built tracker scanned for all three "
        "names the queue record carries (Jonathan Williams and "
        "Esin Tureci absent -- both new to the book; the surname "
        "Williams occurring four times, all Harold Williams and "
        "Lauren Williams, different people; Olga Russakovsky "
        "absent -- thanked in v1's acknowledgments, third "
        "author of the ICML 2026 proceedings version, checked "
        "with the byline); the web searched for the work with "
        "phext and for the three authors with phext and the "
        "Exocortex (no tie; the public record is the Princeton "
        "latent-reasoning and RL-for-reasoning line, the named "
        "repository, and the work's standing at ICML 2026); "
        "Will's Twitter archive (download of 2026-11-21) "
        "searched for all three names, the lead author's handle "
        "and address, and the work itself (no hit in tweets, "
        "likes, followers or following); and the construction "
        "compared against the dated record of Will's work (RLTT "
        "descending from cited prior art -- GRPO's "
        "group-relative objective, Ouro's looped architecture, "
        "the GSNR instrument of Liu et al. -- no term, frame, "
        "or construction of Will's is used, with or without "
        "naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov65_13 + ov65_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct64_16 = '''    "1.1.1/1.1.1/64.1.6": "Paper 046 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the three authors or the work, and Weihao Liu stands in the book already as Paper 038's lead author — this is his second filing",'''
ct_new = '''
    "1.1.1/1.1.1/65.1.1": "Paper 047 delta: RLTT -- outcome reward distributed across the whole latent thought trajectory (Williams & Tureci, arXiv:2602.10520) -- twelve concepts (1.2.635-1.2.646), no revision of held concepts, cluster AT extended (its eighth paper; the trajectory trained by reward, its second training-time member after Paper 043 and its first reinforcement-learning one), no foundation, no word coined, the J crossing condition of 62.2.2 weighed at 65.2.2 and not crossed (the reward inspects the emitted answer, never a latent state; the trajectory is credited as one object), Restructuring Pass #29 fired (the 640-concept line crossed), two claims by receipt (the house recomputation of the paper's printed arithmetic at 65.1.3; the author check at 65.1.6), a network taking-in (rank 12 of the reference frontier; the queue record named a third author the v1 byline does not carry -- the filing follows the held text), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/65.1.3": "Paper 047 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (eighty scripted checks, seventy-six exact: Table 2's sixteen row averages and every printed gain; the Table 3, Table 5 and Table 9 identities; Table 10's GSNR directions; Table 1's GRPO row and relative cost; Appendix A.9's exhibited computations; the four failures -- Appendix A.6's two-loop prose delta against its own table, Table 1's RLTT row against its own total, the 10.0% headline against both its bases, and Appendix A.3's variation claim on MBPP -- caveats at 65.1.4)",
    "1.1.1/1.1.1/65.1.6": "Paper 047 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the three names or the work; the book's Williamses are two other people, and the queue record's third name is not an author of the version filed",'''
rep(ct64_16, ct64_16 + ct_new, "claim_tighten")

ev64_16 = '''        "1.1.1/1.1.1/64.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2602.10229v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the built tracker scanned for all three authors by full name -- Dehai Min and Lu Cheng absent, Weihao Liu present as Paper 038's lead author; the web searched for the work with phext and for the authors with phext and the Exocortex; Will's Twitter archive of 2026-11-21 searched for all three names and for the work -- no hit; its only Cheng string of the shape is Lulu Cheng Meservey, a different person)",'''
ev_new = '''
        "1.1.1/1.1.1/65.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (Table 2's row averages and printed gains; the Table 3, Table 5 and Table 9 cross-table identities; Table 10's GSNR directions; Table 1's step-time arithmetic; Appendix A.9's exhibited computations), the check script and its run record kept with the taking-in, recorded at 65.1.3 of the built phext",
        "1.1.1/1.1.1/65.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2602.10520v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the built tracker scanned for all three names the queue record carries -- Williams and Tureci absent, the surname's four occurrences being Harold Williams and Lauren Williams, Russakovsky absent; the web searched for the work and for the authors' names with phext; Will's Twitter archive of 2026-11-21 searched for all three names, the lead author's handle, and the work -- no author found)",'''
rep(ev64_16, ev64_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
