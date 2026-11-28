#!/usr/bin/env python3
"""Extractor edits for Paper 044. Mirrors edit_extractor_p043.py.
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

rep('EXPECTED_SHA = "b102b3821deb3a610c411d138fce547f24254a90fb010e0d99d6f5f6000833db"',
    'EXPECTED_SHA = "d61befae4cb40f6f915df8d8d7d420bd7769a6f21a6d2429b14a215798da2de6"',
    "sha")
rep('    61: "arXiv:2606.31779",',
    '    61: "arXiv:2606.31779",\n    62: "arXiv:2509.26314",',
    "chapter source")
rep('''    if scroll_no <= 599:
        return "arXiv:2606.31779"''',
    '''    if scroll_no <= 599:
        return "arXiv:2606.31779"
    if scroll_no <= 610:
        return "arXiv:2509.26314"''',
    "concept source")

ov62_13 = '''    "1.1.1/1.1.1/62.1.3": (
        "True",
        "verified",
        "The house check for Paper 044, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables by script (Table 1 entire -- LTO's row "
        "the maximum in all five dataset columns and "
        "latent-reward weighted voting the strongest baseline "
        "in all five, as the text claims; Table 2 entire -- LTO "
        "the maximum in all twenty model-dataset cells; the "
        "headline relative gain exact, OLMo-7B on GSM8K 0.124 "
        "to 0.252 = +103.2 percent against the printed up to "
        "103%; Appendix G.4's correct-pool splits summing to "
        "1000 at 16, 24 and 32 steps and its printed bounds "
        "recomputing exactly at 16 steps (0.573) and 32 steps "
        "(0.546) and at 24 steps from the section's own stated "
        "split (0.554); Appendix A5's reward-computation "
        "speedups recomputing between 80x and 566x across the "
        "five datasets; Appendix A3's step sweep internally "
        "ordered as printed; the three theorems read, the "
        "closed form the standard KL-regularized optimum, the "
        "sampler's exactness following by the cancellation its "
        "proof exhibits, the bound composing Jensen and Pinsker "
        "in the stated order; the script's two failures both "
        "one-unit internal inconsistencies -- Appendix G.4's "
        "worked 24-step formula printing an addend of 85 where "
        "its own split and bound require 86, and the MBPP "
        "training count at 374 in Appendix F.1 against 373 in "
        "Appendix F.2 -- recorded as caveats at 62.1.4) -- as "
        "recorded at 62.1.3.",
    ),
'''
ov62_16 = '''    "1.1.1/1.1.1/62.1.6": (
        "True",
        "verified",
        "The author check for Paper 044, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and scanned (no 'phext', 'scroll', 'Exocortex', "
        "'Mirrorborn', 'CYOA', 'SBOR', 'Bickford'; the word "
        "'coordinates' only in Appendix C's intrinsic-dimension "
        "definition, ordinary usage); its references read with "
        "it (the latent-reasoning descent entire, including "
        "Geiping et al. 2025, the base model's paper); the web "
        "searched for the authors and for the work with phext "
        "(no tie; the authors' public record is the "
        "latent-thinking line at Ohio State, the work already "
        "cited by the latent chain-of-thought survey "
        "literature); Will's Twitter archive (download of "
        "2026-11-21) searched for all three names and for "
        "their Ohio State addresses (no hit in tweets, likes, "
        "followers or following); and the construction "
        "compared against the dated record of Will's work (a "
        "classifier over latent trajectories spent as a reward "
        "model, descending from cited prior art -- no term, "
        "frame, or construction of Will's is used, with or "
        "without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov62_13 + ov62_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct61_16 = '''    "1.1.1/1.1.1/61.1.6": "Paper 043 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; Will's archive holds two of his tweets addressed to the senior author, phext named to him in 2025 -- exposure documented, uptake none",'''
ct_new = '''
    "1.1.1/1.1.1/62.1.1": "Paper 044 delta: Latent Thinking Optimization -- the latent trajectory mined for a verdict on itself and selection by the verdict (Du, Dong & Ning, arXiv:2509.26314) -- eleven concepts (1.2.600-1.2.610), no revision of held concepts, cluster AT extended a fifth time (the trajectory as its own judge: a probe trained on the model's own trajectories prices a thought's correctness, and the sampling distribution is tilted by the price, the tilt closed-form, its sampler exact, its error bounded), one foundation (the Kullback-Leibler divergence, 1.3.371), two claims by receipt (the house recomputation of the paper's printed arithmetic at 62.1.3; the author check at 62.1.6), Restructuring Pass #27 fired (the 600-concept line crossed), a network taking-in (rank 9 of the reference frontier), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/62.1.3": "Paper 044 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (Table 1's best cells and strongest baselines in all five columns; Table 2's best in all twenty cells; the 103 percent headline exact at +103.2; Appendix G.4's splits summing and its bounds recomputing, at 24 steps from the section's own split; Appendix A5's speedups 80x to 566x; Appendix A3's ordering as printed; the three theorems read and consistent; the two failures one-unit internal inconsistencies -- G.4's worked formula addend 85 against its split's 86, and MBPP at 374 training problems in F.1 against 373 in F.2 -- caveats at 62.1.4)",
    "1.1.1/1.1.1/62.1.6": "Paper 044 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the three authors",'''
rep(ct61_16, ct61_16 + ct_new, "claim_tighten")

ev61_16 = '''        "1.1.1/1.1.1/61.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2606.31779v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its eighty-eight references read with it; the web searched for the work and for the authors' names with phext; Will's Twitter archive of 2026-11-21 searched for all three names and for the work -- Fan and Svete absent, the work absent, and two of Will's own tweets addressing @Kangwook_Lee, phext named to him on 2025-04-25)",'''
ev_new = '''
        "1.1.1/1.1.1/62.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (Table 1's and Table 2's best-cell and baseline checks; the OLMo-7B GSM8K relative gain; Appendix G.4's split sums and bound recomputations; Appendix A5's timing ratios; Appendix A3's ordering), the check script and its run record kept with the taking-in, recorded at 62.1.3 of the built phext",
        "1.1.1/1.1.1/62.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2509.26314v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the web searched for the authors and for the work with phext; Will's Twitter archive of 2026-11-21 searched for all three names and their Ohio State addresses -- no author found)",'''
rep(ev61_16, ev61_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
