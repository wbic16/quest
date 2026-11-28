#!/usr/bin/env python3
"""Extractor edits for Paper 048. Mirrors edit_extractor_p047.py.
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

rep('EXPECTED_SHA = "05c06bd2c9a17de82e1fcd89004f7c9c65ee9f3fe1add922342d4036d6b7c9bd"',
    'EXPECTED_SHA = "efab479e67589d5d417c57318892ef621157a4710adc67b926397868f6d4e9cd"',
    "sha")
rep('    65: "arXiv:2602.10520",',
    '    65: "arXiv:2602.10520",\n    66: "arXiv:2502.05171",',
    "chapter source")
rep('''    if scroll_no <= 646:
        return "arXiv:2602.10520"''',
    '''    if scroll_no <= 646:
        return "arXiv:2602.10520"
    if scroll_no <= 658:
        return "arXiv:2502.05171"''',
    "concept source")

ov66_13 = '''    "1.1.1/1.1.1/66.1.3": (
        "True",
        "verified",
        "The house check for Paper 048, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables and text by script (forty-nine checks, "
        "forty-six exact -- the effective depth 2 + 4 x 32 + 2 "
        "= 132 printed in both Section 3.2 and Section 4.1; the "
        "8 real layers read from the source's own markup; 55 x "
        "96 = 5280; the parameter split summing to 3.5B; the "
        "materialized-parameter identity 0.5 + 1.5 + 1.5 x 32 = "
        "50.0B, the abstract's equivalence to the digit; the "
        "training run's AFU exact at 87.0% single-node and "
        "41.6-51.2% at scale against the measured 125 TFLOP/s "
        "peak; the 4096-device fleet, the 16,777,216-token "
        "step, the implied 47,400 steps against 47,000 "
        "printed; Table 5's delta column exact in all ten rows "
        "and its 32-iteration figure identical to Table 1's; "
        "Table 4's final pair identical to Table 2's; the '5 "
        "times better' recomputing to 4.96; Section 5.2's "
        "comparison prose holding; the EMA's improvement "
        "holding in both extractions; Table 6's prose "
        "roundings exact; Table 1's progression rising in 23 "
        "of 24 steps, the one reversal a tenth of a point on "
        "SciQ -- the script's three failures all print class: "
        "Section 4.1's learning rate 5 x 10^-4 matching "
        "neither run value Section 4.3 prints (4 x 10^-4, 4 x "
        "10^-5), Appendix A.2's fleet totals carrying PFLOP/s "
        "numbers under an exaFLOP label, and Section 6.1's "
        "'standard: 5.63' matching no baseline row of its own "
        "Table 6 -- recorded as caveats at 66.1.4) -- as "
        "recorded at 66.1.3.",
    ),
'''
ov66_16 = '''    "1.1.1/1.1.1/66.1.6": (
        "True",
        "verified",
        "The author check for Paper 048, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and scanned (no 'phext', 'scroll', 'Exocortex', "
        "'Mirrorborn', 'CYOA', 'SBOR', 'Bickford'); its "
        "references read with it (the deep-thinking and "
        "equilibrium-model lines, the latent-reasoning "
        "families the book already holds); the built tracker "
        "scanned for all nine surnames (McLeish, "
        "Kirchenbauer, Singh, Bartoldson, Kailkhura, Bhatele "
        "and Goldstein absent -- new to the book in every "
        "sense; Geiping occurring ten times, never as an "
        "ingested author -- the cited lead of this work at "
        "1.2.523, in the author checks of Chapters 56, 58 and "
        "60, four times in Chapter 62 whose base model his "
        "paper supplies, and in Chapter 65's imports; Jain "
        "occurring five times, all Saksham Jain of Paper 017, "
        "a different person from Neel Jain); the web searched "
        "for the work with phext and for the lead and senior "
        "authors with phext and the Exocortex (no tie; the "
        "public record is the Tübingen / Maryland / Livermore "
        "recurrent-depth line, the named model and repository, "
        "and the work's standing at NeurIPS 2025); Will's "
        "Twitter archive (download of 2026-11-21) searched for "
        "all nine names, for Huginn, and for the work itself "
        "(no hit in tweets, likes, followers or following); "
        "and the construction compared against the dated "
        "record of Will's work (the recurrent-depth "
        "construction descending from cited prior art -- the "
        "deep-thinking line's input injection and random "
        "initial state, equilibrium-model theory, Takase "
        "initialization -- no term, frame, or construction of "
        "Will's is used, with or without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov66_13 + ov66_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct65_16_tail = '''and the queue record's third name is not an author of the version filed",'''
ct_new = '''
    "1.1.1/1.1.1/66.1.1": "Paper 048 delta: Huginn -- the recurrent trajectory pretrained into existence at scale (Geiping et al., arXiv:2502.05171) -- twelve concepts (1.2.647-1.2.658), no revision of held concepts, cluster AT extended (its ninth paper; the cluster's substrate, filed last of the nine in the walk's order and first in the field's), no foundation, no word coined, the J crossing condition of 62.2.2 weighed at 66.2.2 and not crossed (the convergence exit reads only the trajectory's own successive states and returns stop-or-continue, not a verdict; the speculative verifier is the same trajectory deepened), no restructuring pass due (658 concepts, short of the 660 line; Paper 057 not reached), two claims by receipt (the house recomputation of the paper's printed arithmetic at 66.1.3; the author check at 66.1.6), a network taking-in (rank 13 of the reference frontier; the queue record carried the identifier alone), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/66.1.3": "Paper 048 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (forty-nine scripted checks, forty-six exact: the architecture's depth, width and parameter identities; the run's AFU, fleet, step and token arithmetic; Table 5's delta column and the Table 1/Table 4 cross-identities; the 4.96 ratio under the '5 times' claim; Section 5.2's comparisons; the EMA direction; Table 6's roundings; the three failures -- the learning rate printed three ways, the appendix's exaFLOP unit, and Section 6.1's 'standard' score against its own table -- caveats at 66.1.4)",
    "1.1.1/1.1.1/66.1.6": "Paper 048 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the nine authors or the work; Geiping stands in the book as a cited name only, and the book's Jain is Saksham Jain, a different person",'''
rep(ct65_16_tail, ct65_16_tail + ct_new, "claim_tighten")

ev65_16_tail = '''searched for all three names, the lead author's handle, and the work -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/66.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed text and tables (the architecture and run arithmetic of Sections 3-4 and Appendix A.2; Tables 1-6's internal and cross-table relations; Section 5's comparison prose), the check script and its run record kept with the taking-in, recorded at 66.1.3 of the built phext",
        "1.1.1/1.1.1/66.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2502.05171v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the built tracker scanned for all nine surnames -- seven absent entirely, Geiping present ten times as a cited name only, Jain's five occurrences all Saksham Jain; the web searched for the work with phext and for the lead and senior authors with phext and the Exocortex; Will's Twitter archive of 2026-11-21 searched for all nine names, for Huginn, and for the work -- no author found)",'''
rep(ev65_16_tail, ev65_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
