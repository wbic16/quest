#!/usr/bin/env python3
"""Extractor edits for Paper 040 (+ the Chapter 50 addendum).
Mirrors edit_extractor_p039.py. EXPECTED_SHA is the Phase A build;
after Phase B the driver re-points it at the final sha."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "94e64fe7319f8781d9a2d43125f7e02bb60f241148d974ca23c44cbb3c9f73d6"',
    'EXPECTED_SHA = "2d839254c99b519e6855570ff38f0ac69b2d3a6566698eb1e17ab384f03adbbb"',
    "sha")
rep('    57: "arXiv:2602.18232",',
    '    57: "arXiv:2602.18232",\n    58: "arXiv:2605.23872",',
    "chapter source")
rep('''    if scroll_no <= 546:
        return "arXiv:2602.18232"''',
    '''    if scroll_no <= 546:
        return "arXiv:2602.18232"
    if scroll_no <= 560:
        return "arXiv:2605.23872"''',
    "concept source")

ov58_13 = '''    "1.1.1/1.1.1/58.1.3": (
        "True",
        "verified",
        "The house check for Paper 040, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables (Table 3 eight of thirteen deltas exact "
        "at printed precision, five off by exactly one displayed "
        "unit; Table 4 all eighteen deltas exact; Section 3.5's "
        "percentages consistent, 27/45 = 60.0%, 12/45 = 26.7%, "
        "39/45 = 86.7%; Table 9 eleven of fourteen exact, three "
        "off by 0.001; Appendix H three of five exact; Appendix "
        "I's overheads matching; the abstract's headlines "
        "matching their tables; Appendices B.1 and B.2 read, the "
        "telescoping sound and the blend re-derived) -- the "
        "paper's claims agree with its tables at every point "
        "checked, bar the framing tensions recorded at 58.1.4, "
        "as recorded at 58.1.3.",
    ),
'''
ov58_16 = '''    "1.1.1/1.1.1/58.1.6": (
        "True",
        "verified",
        "The author check for Paper 040, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and searched (no occurrence of 'phext', 'scroll', "
        "'coordinate addressing', 'Exocortex', 'Mirrorborn', "
        "'CYOA' or 'SBOR' in the work); its 102 references read "
        "with it; the web searched for the authors and for their "
        "names with phext (no tie; their public record is "
        "machine learning research at the University of Texas at "
        "Austin); Will's Twitter archive (download of 2026-11-21) "
        "searched for all five names and the title (no author "
        "found); and the construction compared against the dated "
        "record of Will's work (the paper descends from the "
        "universal and recurrent-depth Transformers and the "
        "latent-reasoning families, all cited -- no term, frame, "
        "or construction of Will's is used, with or without "
        "naming).",
    ),
'''
ov50_17 = '''    "1.1.1/1.1.1/50.1.7": (
        "True",
        "verified",
        "The Chapter 50 addendum, written by Emise 2026-11-24 in "
        "the taking-in of Paper 040: it records Will's ruling of "
        "2026-11-21 (22:19 CST) tightening the step for 1.2.460 "
        "-- True/verified only on independent-kernel checking of "
        "the five endpoints on a post-fix toolchain (4.36.0-class "
        "with nanoda and leanchecker-paranoid), not on the "
        "artifact's own Lean 4.33.1 build or axiom printout -- "
        "and the house's independent verification of the build "
        "leg's clean completion on 2026-11-23 (175,187 compiled "
        "objects matching the source count; Main.olean present "
        "and newest; a re-run of lake build Main completed "
        "successfully, exit 0; the five endpoints' axioms exactly "
        "[propext, Classical.choice, Quot.sound]). The claim "
        "1.2.460 itself is not moved by the addendum and stands "
        "attributed.",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov58_13 + ov58_16 + ov50_17 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct57_16 = '''    "1.1.1/1.1.1/57.1.6": "Paper 039 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
ct_new = '''
    "1.1.1/1.1.1/58.1.1": "Paper 040 delta: Training-Free Looped Transformers (Chen, Li, Liang, Lao & Liu) -- fourteen concepts (1.2.547-1.2.560), no revision of held concepts, cluster AT extended (the trajectory manufactured by retrofit and integrated to its trained endpoint), one foundation (an explicit Runge-Kutta method, 1.3.369), one claim by receipt (the house check of the paper's internal arithmetic at 58.1.3), the second network taking-in (reference traversal from Chapter 56's bibliography, queue rank 6), outside the pre-registered sample, no seal; the same pass writes the Chapter 50 addendum at 50.1.7",
    "1.1.1/1.1.1/58.1.3": "Paper 040 house check: the paper's printed arithmetic recomputed from its printed tables by Emise on 2026-11-24 (Table 3 eight of thirteen deltas exact, five off by exactly one displayed unit; Table 4 all eighteen deltas exact; Section 3.5's percentages consistent; Table 9 eleven of fourteen exact, three off by 0.001; Appendix H three of five exact, two off by one unit; Appendix G.2's MBPP delta exact, its MMLU-Pro delta off by one unit; Appendix I's overheads matching at printed precision; the abstract's headlines matching their tables; the two proofs of Appendices B.1 and B.2 read and sound, one cosmetic typo)",
    "1.1.1/1.1.1/58.1.6": "Paper 040 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum (2026-11-24): the step for 1.2.460 tightened by Will's ruling of 2026-11-21 -- independent-kernel checking on a post-fix toolchain, not the artifact's own 4.33.1 build or axiom printout; the build leg's clean completion of 2026-11-23 recorded with its evidence; 1.2.460 stands attributed",'''
rep(ct57_16, ct57_16 + ct_new, "claim_tighten")

ev57_16 = '''        "1.1.1/1.1.1/57.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2602.18232v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its references read with it; the web searched for the authors and their names with phext; Will's Twitter archive of 2026-11-21 searched for all seven names and the title -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/58.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (the check script and its run record kept with the taking-in: every printed delta of Tables 3 and 4 recomputed from the printed cells; Section 3.5's percentages recomputed from the cell counts; Table 9's deltas recomputed against the printed 56.113 reference; Appendix H's subject deltas and Appendix G.2's cache deltas recomputed; Appendix I's overheads recomputed from the printed seconds; the abstract's and introduction's headlines compared against their tables; Appendices B.1 and B.2 read entire), recorded at 58.1.3 of the built phext",
        "1.1.1/1.1.1/58.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2605.23872v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its 102 references read with it; the web searched for the authors and their names with phext; Will's Twitter archive of 2026-11-21 searched for all five names and the title -- no author found)",
        "1.1.1/1.1.1/50.1.7": "the addendum's own record: Will's ruling received 2026-11-21 22:19 CST, and the house's verification of 2026-11-23 run independently of the build log (project.olean counted at 175,187 against the source count; Main.olean present, modified 2026-11-23 16:24:11 CST, newest in the tree; lake build Main re-run to 'Build completed successfully (183893 jobs)', exit 0; the axiom printout for the five endpoints depending on exactly [propext, Classical.choice, Quot.sound]), recorded at 50.1.7 of the built phext",'''
rep(ev57_16, ev57_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
