#!/usr/bin/env python3
"""Extractor edits for Paper 043. Mirrors edit_extractor_p042.py.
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

rep('EXPECTED_SHA = "decfcefdfcae73ec82643591a2c3f363d86863b1f5f12c9c96316c0ae5834197"',
    'EXPECTED_SHA = "9441a864121c3bf7086a383c3e5f5f769b13cac4bd0be5deb083a52d1f0c253a"',
    "sha")
rep('    60: "arXiv:2606.18023",',
    '    60: "arXiv:2606.18023",\n    61: "arXiv:2606.31779",',
    "chapter source")
rep('''    if scroll_no <= 587:
        return "arXiv:2606.18023"''',
    '''    if scroll_no <= 587:
        return "arXiv:2606.18023"
    if scroll_no <= 599:
        return "arXiv:2606.31779"''',
    "concept source")

ov61_13 = '''    "1.1.1/1.1.1/61.1.3": (
        "True",
        "verified",
        "The house check for Paper 043, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables by script (Table 1's twenty-four "
        "out-of-domain averages exact at printed precision under "
        "the caption's own rule; Section 4.2's deltas exact -- "
        "CODI + SIM-CoT level at GPT-2 and 9.2 points behind at "
        "3B, LOTUS's in-domain distances 1.4, 1.1 and 1.5 points, "
        "LOTUS + CODI's 0.9, KaVa's gap widening 1.9 to 5.8 from "
        "Table 13; Table 2's four phase sums exact and its "
        "speedups following from the printed phases, 2.5x, 1.2x "
        "and 2.1x; Table 4 agreeing with Table 1 on shared cells "
        "and its no-supervision row exceeding CODI + SIM-CoT as "
        "claimed; Tables 7 and 8's Kc products exact and Table "
        "8's prose deltas at the rounding grain, its latency "
        "range 30.3 ms against the printed about 30; Table 10's "
        "ordering ground-truth << unseen << random in all four "
        "rows; Table 13's shared rows identical to Table 1's; "
        "Table 14's SVAMP lead and GSM-Hard gap as the prose "
        "states; Appendix D's GPT-2 prefix 78 = 6 x 13 exact; "
        "the script's one failure Table 3's printed 6.9x against "
        "the ratio of its printed latencies, 6.84, recorded as a "
        "caveat at 61.1.4) -- as recorded at 61.1.3.",
    ),
'''
ov61_16 = '''    "1.1.1/1.1.1/61.1.6": (
        "True",
        "verified",
        "The author check for Paper 043, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and searched (no 'phext', 'scroll', 'coordinate "
        "addressing', 'Exocortex', 'Mirrorborn', 'CYOA', "
        "'SBOR'); its eighty-eight references read with it (the "
        "latent-reasoning and looped-Transformer lineages "
        "entire, including the authors' own Looped Transformers "
        "for Length Generalization, ICLR 2025); the web searched "
        "for the work and for the authors' names with phext (no "
        "tie; the work's public record is the paper, its "
        "released code, and the field's catalogues); Will's "
        "Twitter archive (download of 2026-11-21) searched for "
        "all three names and for the work (Fan and Svete absent; "
        "the work absent; two of Will's own tweets address "
        "@Kangwook_Lee -- a wave of 2024-09-27 and, on "
        "2025-04-25, phext named to him in public -- exposure "
        "documented, no reply, citation or uptake standing in "
        "the archive or in the work); and the construction "
        "compared against the dated record of Will's work (a "
        "looped padded Transformer grounded on gold CoT tokens, "
        "descending from cited prior art including the authors' "
        "own -- no term, frame, or construction of Will's is "
        "used, with or without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov61_13 + ov61_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct60_16 = '''    "1.1.1/1.1.1/60.1.6": "Paper 042 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
ct_new = '''
    "1.1.1/1.1.1/61.1.1": "Paper 043 delta: LOTUS -- the latent trajectory trained into alignment with the gold CoT chain (Fan, Svete & Lee, arXiv:2606.31779) -- twelve concepts (1.2.588-1.2.599), no revision of held concepts, cluster AT extended a fourth time (the trajectory trained: blocks pinned to gold steps and supervised through the model's own head, the chain read back from the post-loop states), no foundation and no defined word, two claims by receipt (the house recomputation of the paper's printed arithmetic at 61.1.3; the author check at 61.1.6), a network taking-in (rank 8 of the reference frontier), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/61.1.3": "Paper 043 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (Table 1's twenty-four out-of-domain averages exact under the caption's own rule; Section 4.2's deltas exact, including the 9.2-point gap at 3B and LOTUS's 1.4/1.1/1.5 distances; Table 2's phase sums exact and its speedups following; Table 4 agreeing with Table 1 on shared cells; Tables 7-8's Kc products exact, Table 8's deltas at the rounding grain; Table 10's ordering holding in all four rows; Table 13's shared rows identical to Table 1's; Table 14's SVAMP lead and GSM-Hard gap as stated; Appendix D's prefix 78 exact; the one failure Table 3's printed 6.9x against the ratio of its printed latencies, 6.84, a caveat at 61.1.4)",
    "1.1.1/1.1.1/61.1.6": "Paper 043 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; Will's archive holds two of his tweets addressed to the senior author, phext named to him in 2025 -- exposure documented, uptake none",'''
rep(ct60_16, ct60_16 + ct_new, "claim_tighten")

ev60_16 = '''        "1.1.1/1.1.1/60.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2606.18023v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its twenty references read with it; the web searched for the work and for the authors' names with phext; Will's Twitter archive of 2026-11-21 searched for all nineteen names and for 'LoopCoder' -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/61.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (Table 1's twenty-four out-of-domain averages recomputed by script under the caption's stated rule; Section 4.2's and Table 13's deltas; Table 2's phase sums and speedups; Table 4's agreement with Table 1; Tables 7-8's products and deltas; Table 10's ordering; Table 14's two figures; Appendix D's prefix product), the check script and its run record kept with the taking-in, recorded at 61.1.3 of the built phext",
        "1.1.1/1.1.1/61.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2606.31779v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its eighty-eight references read with it; the web searched for the work and for the authors' names with phext; Will's Twitter archive of 2026-11-21 searched for all three names and for the work -- Fan and Svete absent, the work absent, and two of Will's own tweets addressing @Kangwook_Lee, phext named to him on 2025-04-25)",'''
rep(ev60_16, ev60_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
