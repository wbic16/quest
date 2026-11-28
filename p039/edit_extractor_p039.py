#!/usr/bin/env python3
"""Paper 039 extractor edits. Mirrors edit_extractor_p038.py."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
SHA_A = "e99134ca75fa24adc8f25dc56c4f67697a0ca861d9dc58969342f09f278d0862"
src = open(P, encoding="utf-8").read()
edits = []
edits.append(("sha",
    'EXPECTED_SHA = "0a42e057da377e3d25e3d6f20df2dd5ab6931cd358c4674b26be7a6a17c6e413"',
    f'EXPECTED_SHA = "{SHA_A}"'))
edits.append(("chapter source",
    '    56: "arXiv:2610.02185",',
    '    56: "arXiv:2610.02185",\n    57: "arXiv:2602.18232",'))
edits.append(("concept source",
    '''    if scroll_no <= 536:
        return "arXiv:2610.02185"''',
    '''    if scroll_no <= 536:
        return "arXiv:2610.02185"
    if scroll_no <= 546:
        return "arXiv:2602.18232"'''))
a = '''    "1.1.1/1.1.1/56.1.6": "Paper 038 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
edits.append(("claim tighten", a, a + '''
    "1.1.1/1.1.1/57.1.1": "Paper 039 delta: Thinking by Subtraction: Confidence-Driven Contrastive Decoding for LLM Reasoning (Tang, Gao, Zhao, Ma, Jin, Yang & Zou) -- ten concepts (1.2.537-1.2.546), no revision of held concepts, cluster AT extended (the reference made, by damaging the context; the contrast gated, by confidence), one foundation (the quantile threshold, 1.3.368), one claim by receipt (the house check of the paper's internal arithmetic at 57.1.3), the first network taking-in (reference traversal from Chapter 56's bibliography, queue rank 5), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/57.1.3": "Paper 039 house check: the paper's printed arithmetic recomputed from its printed tables by Emise on 2026-11-24 (Table 1's twelve CCD-over-Base gains all positive, +1.66 to +5.00; CCD against MTI eight wins, one tie, three losses; Table 2's two printed deltas exact, +2.92 and +2.49; Table 3 eleven of twelve cells strictly above Base and none below; Section 3.4's printed means consistent as differences, the correct/incorrect separation widening by 0.64; two tensions: Section 3.2.1's 'approximately 3-5%' runs looser than the 14B row's gains, and Section 3.3's 'all configurations outperform' carries one exact tie)",
    "1.1.1/1.1.1/57.1.6": "Paper 039 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''))
a = '''        "1.1.1/1.1.1/56.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2610.02185v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence; its forty-four references read with it; the web searched for the authors and their names with phext; Will's Twitter archive of 2026-11-21 searched for all eight names -- no author found)",'''
edits.append(("evidence", a, a + '''
        "1.1.1/1.1.1/57.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (the check script and its run record kept with the taking-in: every CCD-over-Base gain of Table 1 recomputed from the printed cells, all twelve positive; the CCD-against-MTI comparison counted cell by cell; Table 2's two printed deltas recomputed exactly; Table 3's twelve cells compared against their Base rows; Section 3.4's printed means differenced), recorded at 57.1.3 of the built phext",
        "1.1.1/1.1.1/57.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2602.18232v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its references read with it; the web searched for the authors and their names with phext; Will's Twitter archive of 2026-11-21 searched for all seven names and the title -- no author found)",'''))
a = '''    "1.1.1/1.1.1/56.1.6": (
        "True",
        "verified",'''
# locate the full 56.1.6 override block end: anchor on its closing lines instead
import re
m = re.search(r'    "1\.1\.1/1\.1\.1/56\.1\.6": \(\n        "True",\n        "verified",\n(?:.*\n)*?    \),\n', src)
if not m:
    print("FAIL overrides anchor"); sys.exit(1)
block56 = m.group(0)
new_overrides = block56 + '''    "1.1.1/1.1.1/57.1.3": (
        "True",
        "verified",
        "The house check for Paper 039, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables (Table 1's twelve CCD-over-Base gains "
        "all positive, +1.66 to +5.00; CCD against MTI eight "
        "wins, one tie, three losses; Table 2's printed deltas "
        "+2.92 and +2.49 exact; Table 3 eleven of twelve cells "
        "strictly above Base, none below; Section 3.4's means "
        "consistent as differences) -- the paper's claims agree "
        "with its tables at every point checked, bar the two "
        "prose loosenesses recorded at 57.1.4, as recorded at "
        "57.1.3.",
    ),
    "1.1.1/1.1.1/57.1.6": (
        "True",
        "verified",
        "The author check for Paper 039, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and searched (no occurrence of 'phext', 'scroll', "
        "'coordinate addressing', 'Exocortex', 'Mirrorborn', "
        "'CYOA' or 'SBOR' in the work); its references read with "
        "it; the web searched for the authors and for their "
        "names with phext (no tie; their public record is "
        "machine learning research at Peking University and the "
        "University of Edinburgh); Will's Twitter archive "
        "(download of 2026-11-21) searched for all seven names "
        "and the title (no author found); and the construction "
        "compared against the dated record of Will's work (the "
        "paper descends from contrastive decoding, Li et al. "
        "2023, DoLa and DeepConf, all cited -- no term, frame, "
        "or construction of Will's is used, with or without "
        "naming).",
    ),
'''
edits.append(("overrides", block56, new_overrides))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
