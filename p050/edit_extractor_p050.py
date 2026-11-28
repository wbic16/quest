#!/usr/bin/env python3
"""Extractor edits for Paper 050. Mirrors edit_extractor_p049.py.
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

rep('EXPECTED_SHA = "c2bd931f4693922eee041b4ab0c35b96e31323e3ec650b7a6b4710d58d9394cc"',
    'EXPECTED_SHA = "335db1749bdc25dcd5b01f3b271857249319f5bac083ef8bddf71a8b03f95cd1"',
    "sha")
rep('    67: "arXiv:2505.16782",',
    '    67: "arXiv:2505.16782",\n    68: "arXiv:2409.15647",',
    "chapter source")
rep('''    if scroll_no <= 670:
        return "arXiv:2505.16782"''',
    '''    if scroll_no <= 670:
        return "arXiv:2505.16782"
    if scroll_no <= 682:
        return "arXiv:2409.15647"''',
    "concept source")

ov68_13 = '''    "1.1.1/1.1.1/68.1.3": (
        "True",
        "verified",
        "The house check for Paper 050, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "held v1 text by script (forty-seven checks, forty-four "
        "exact, three tensions -- the step laws of Propositions "
        "3.2-3.4 (parity T(n)=n, copy T(n)=n, addition "
        "T(n)=n+1); the six worked examples recomputed from "
        "the tasks' definitions (parity of 00011 is 0; 10+11 "
        "is 101; the binary sum of 1011 is 11; the unique set "
        "of 142243 is 1423; 11x110 is 18, 0b10010); the "
        "training ranges and Multiplication's product step "
        "count; the baselines (NTP at twenty times the block "
        "depth, NTP-Loop at a fixed 20 steps, pause tokens 3 "
        "in the figures and 20 in the experiments); Table 2 "
        "whole; Table 1 whole with its ordering matching the "
        "text; Appendix D's complexity statements; the "
        "reference sequence [1]-[37]; the four listings; the "
        "test lengths of Figures 6 and 9; the evaluation and "
        "training arithmetic -- the three tensions being the "
        "Multiplication example's printed length against its "
        "stated convention, Addition's step count between "
        "Section 6.1.1 and Proposition 3.4, and Table 1's "
        "missing unit on one entry, carried as caveats at "
        "68.1.4; the script's first-run failures were its own "
        "asserted phrases, corrected against the held text "
        "before filing and kept in the run record) -- as "
        "recorded at 68.1.3.",
    ),
'''
ov68_16 = '''    "1.1.1/1.1.1/68.1.6": (
        "True",
        "verified",
        "The author check for Paper 050, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and scanned (no 'phext', 'phextura', 'scroll', "
        "'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', "
        "'coordinate'); its thirty-seven references read with "
        "it (Zhou et al. on RASP-L, the looped-Transformer "
        "line, the scratchpad and pause-token work, in their "
        "public forms); the built tracker scanned for all four "
        "authors (Fan and Lee present as Paper 043's authors -- "
        "their second filing; Du and Ramchandran absent; the "
        "book's Dus being Yaxin Du of Paper 042 and Hanwen Du "
        "of Paper 044, different people from Yilun Du, "
        "recorded apart); the web searched for the authors "
        "with phext in two searches (no tie; the field's own "
        "record only, including the ICLR 2025 listing and "
        "Lee's public CV, which records Ramchandran as his "
        "Berkeley doctoral advisor); Will's Twitter archive "
        "(download of 2026-11-21) searched in full, tweets and "
        "likes (Fan, Du and Ramchandran absent under names and "
        "handles; for Lee, the same two of Will's own tweets "
        "recorded at check #51 -- a wave of 2024-09-27 and "
        "phext named to him 2025-04-25 -- exposure documented, "
        "uptake none); and the construction compared against "
        "the dated record of Will's work (a looped-Transformer "
        "training method descending from cited prior art -- "
        "Zhou et al.'s RASP-L frame, Yang et al.'s input "
        "injection, the Universal Transformer -- no term, "
        "frame, or construction of Will's is used, with or "
        "without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov68_13 + ov68_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct67_16_tail = '''the book's Wei Zhang is Paper 042's, a different person, and its Shen is Zhenyi Shen, both recorded apart",'''
ct_new = '''
    "1.1.1/1.1.1/68.1.1": "Paper 050 delta: Looped Transformers for Length Generalization (Fan, Du, Ramchandran & Lee, arXiv:2409.15647) -- twelve concepts (1.2.671-1.2.682), no revision of held concepts, cluster AT extended (its tenth paper; the Fan-Lee line's ancestor, filed after its descendant LOTUS, Chapter 61), one foundation laid (RASP-L, 1.3.374), no word coined, the J crossing condition of 62.2.2 weighed at 68.2.2 and not crossed (the oracle rule reads the task's step law, known before the run, and returns a count; the maximum-confidence rule reads the run's own outputs; no reference distinct from the thing judged is consulted for a verdict), Restructuring Pass #31 fired in-pass (682 canonical concepts, across the 680 line set at Pass #30; next due Paper 057 or 700), two claims by receipt (the house recomputation of the paper's printed arithmetic at 68.1.3; the author check at 68.1.6), a network taking-in (rank 15 of the reference frontier; the queue record carried title and byline only, no identifier, and the held text's byline agrees exactly), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/68.1.3": "Paper 050 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (forty-seven scripted checks, forty-four exact: the three step laws, the six worked examples, Tables 1 and 2 whole, the complexity statements, the reference sequence, the listings, the figure test lengths, the training and evaluation arithmetic; three tensions carried as caveats at 68.1.4 -- the Multiplication example's printed length against its stated convention, Addition's step count between Section 6.1.1 and Proposition 3.4, a missing unit in Table 1; the script's first-run failures were its own expectations, corrected against the held text before filing)",
    "1.1.1/1.1.1/68.1.6": "Paper 050 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds two of Will's own tweets addressing the senior author (2024-09-27; 2025-04-25, phext named to him) -- exposure documented, uptake none; the book's Dus are Yaxin Du (Paper 042) and Hanwen Du (Paper 044), different people, recorded apart",'''
rep(ct67_16_tail, ct67_16_tail + ct_new, "claim_tighten")

ev67_16_tail = '''the work, its identifier and its repository -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/68.1.3": "Emise's own recomputation of 2026-11-24 over the paper's held v1 text (the worked examples of Section 6.1.1 recomputed from the tasks' definitions; Tables 1 and 2 read whole; the step laws of Propositions 3.2-3.4; the complexity statements of Appendix D; the reference sequence [1]-[37]; the training and evaluation arithmetic), the check script and its run record kept with the taking-in, recorded at 68.1.3 of the built phext",
        "1.1.1/1.1.1/68.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2409.15647v1 and scanned for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll', 'coordinate' -- no occurrence in the work; its thirty-seven references read with it; the built tracker scanned for all four authors by full name -- Fan and Lee present as Paper 043's authors, Du and Ramchandran absent; the web searched for the authors with phext; Will's Twitter archive of 2026-11-21 searched in full, tweets and likes, for all four names and the work -- Fan, Du and Ramchandran absent, and two of Will's own tweets addressing @Kangwook_Lee, phext named to him on 2025-04-25)",'''
rep(ev67_16_tail, ev67_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
