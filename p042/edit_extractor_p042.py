#!/usr/bin/env python3
"""Extractor edits for Paper 042. Mirrors edit_extractor_p041.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha. NOTE: no Lean re-proof consumes
this registry in this pass — Lean was exiled by Will's ruling of
2026-11-24 mid-pass; the registry is still drawn and the section
regenerated, as every pass before this one did."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "41995b56c96542b751a12c7576b70a16fa1f1c73d20cc30aa1fd1cf346ab03b0"',
    'EXPECTED_SHA = "8ed1dbc3c2edf206434315c4116f4cb435a4a9d857abcc780d2ec77dd06d7675"',
    "sha")
rep('    59: "Paper 041 (Alperen Keles, \'Ephyra: A New Agentic Property-Based Testing Library\', Datadog engineering blog, datadoghq.com/blog/ai/agentic-property-based-testing-with-ephyra, 2026-11-24; companion paper arXiv:2611.23282)",',
    '    59: "Paper 041 (Alperen Keles, \'Ephyra: A New Agentic Property-Based Testing Library\', Datadog engineering blog, datadoghq.com/blog/ai/agentic-property-based-testing-with-ephyra, 2026-11-24; companion paper arXiv:2611.23282)",\n    60: "arXiv:2606.18023",',
    "chapter source")
rep('''    if scroll_no <= 574:
        return "Paper 041 (Keles, Datadog blog 2026-11-24; arXiv:2611.23282)"''',
    '''    if scroll_no <= 574:
        return "Paper 041 (Keles, Datadog blog 2026-11-24; arXiv:2611.23282)"
    if scroll_no <= 587:
        return "arXiv:2606.18023"''',
    "concept source")

ov60_13 = '''    "1.1.1/1.1.1/60.1.3": (
        "True",
        "verified",
        "The house check for Paper 042, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables by script (Table 2's eighteen row "
        "averages recomputed under the caption's own rule -- "
        "seventeen exact at printed precision, the R = 4 row's "
        "cells averaging 35.7 against the printed 34.3, a "
        "difference of 1.4 points with its direction "
        "undetermined and nothing resting on it; the headline "
        "deltas exact -- SWE-bench Verified +21.4, Multi-SWE "
        "+17.0, the three-loop SWE-bench figure 15.4 below "
        "baseline; Table 4's five deltas all exact and its "
        "instruct row agreeing with Table 2's R = 2 row on the "
        "shared benchmarks; Section 4.3's single-digit "
        "loop-alone gains verified on the shared benchmarks; "
        "Table 3's output-shift and effective-rank maxima at "
        "loop 2 as marked, its step-size maximum at loop 4; "
        "Table 6's shares summing to 99.9, the rounding grain; "
        "Appendix B's configuration recomputing to about 7.2B "
        "parameters against the printed approximately 7B) -- "
        "as recorded at 60.1.3.",
    ),
'''
ov60_16 = '''    "1.1.1/1.1.1/60.1.6": (
        "True",
        "verified",
        "The author check for Paper 042, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and mechanically searched (no 'phext', 'scroll', "
        "'coordinate addressing', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR'); its twenty references read with it "
        "(the looped-Transformer lineage entire, the parallel "
        "loop Transformer itself cited as reference [16]); the "
        "web searched for the work and for the authors' names "
        "with phext (no tie; their public record is the "
        "LoopCoder line, the first LoopCoder at Findings of ACL "
        "2026); Will's Twitter archive (download of 2026-11-21) "
        "searched for all nineteen names and for 'LoopCoder' "
        "(no author found); and the construction compared "
        "against the dated record of Will's work (a parallel "
        "looped architecture on a cited 2025 architecture, and "
        "a per-loop diagnostic method -- no term, frame, or "
        "construction of Will's is used, with or without "
        "naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov60_13 + ov60_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct59_16 = '''    "1.1.1/1.1.1/59.1.6": "Paper 041 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
ct_new = '''
    "1.1.1/1.1.1/60.1.1": "Paper 042 delta: LoopCoder-v2 -- the parallel loop Transformer's loop count priced loop by loop (Yang et al., arXiv:2606.18023) -- thirteen concepts (1.2.575-1.2.587), no revision of held concepts, cluster AT extended a third time (the trajectory priced: neighbour-shifted states, a frozen first-loop cache, a fixed per-loop offset tax against a collapsing gain), no foundation and no defined word, two claims by receipt (the house recomputation of the paper's printed arithmetic at 60.1.3; the author check at 60.1.6), a network taking-in (rank 7 of the reference frontier), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/60.1.3": "Paper 042 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (Table 2's eighteen row averages under the caption's own rule -- seventeen exact, the R = 4 row's cells averaging 35.7 against the printed 34.3, direction undetermined, nothing resting on it; headline deltas exact; Table 4's five deltas exact and its instruct row agreeing with Table 2 on the shared benchmarks; Section 4.3's single-digit loop-alone gains verified there; Table 3's output-shift and effective-rank maxima at loop 2, its step-size maximum at loop 4 unmarked; Table 6's shares summing to 99.9, the rounding grain; Appendix B's configuration recomputing to about 7.2B parameters against the printed approximately 7B)",
    "1.1.1/1.1.1/60.1.6": "Paper 042 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
rep(ct59_16, ct59_16 + ct_new, "claim_tighten")

ev59_16 = '''        "1.1.1/1.1.1/59.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the blog read entire and mechanically searched for 'phext' -- no occurrence; the companion paper read entire in HTML form at arXiv:2611.23282v1 and searched for 'phext' and 'Exocortex' -- no occurrence; its forty references read with it; the web searched for the author and for his name with phext; Will's Twitter archive of 2026-11-21 searched for the author and the work -- no author found, the only 'Keles' substrings belonging to Vladimir Keleshev)",'''
ev_new = '''
        "1.1.1/1.1.1/60.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (Table 2's eighteen row averages recomputed by script under the caption's stated rule; Table 4's deltas and its agreement with Table 2; Table 3's column maxima against its underline marks; Table 6's share sum; Appendix B's parameter count from its printed configuration), the check script and its run record kept with the taking-in, recorded at 60.1.3 of the built phext",
        "1.1.1/1.1.1/60.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2606.18023v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its twenty references read with it; the web searched for the work and for the authors' names with phext; Will's Twitter archive of 2026-11-21 searched for all nineteen names and for 'LoopCoder' -- no author found)",'''
rep(ev59_16, ev59_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
