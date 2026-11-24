#!/usr/bin/env python3
"""Extractor edits for Paper 036 (mirrors edit_extractor_p035.py)."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
edits = []
edits.append(("sha",
    'EXPECTED_SHA = "418d0676ef6321554cc5b24ea7eb6ed59b61a81095f162662e7e9ac2752ac09b"',
    'EXPECTED_SHA = "2b6eb4a45816176c8ac6f93984cc45c77783626b0ed22873ae0a4593b90bafcb"'))
edits.append(("chapter_source",
    '''    53: "arXiv:2611.23658",
}''',
    '''    53: "arXiv:2611.23658",
    54: "arXiv:2611.25367",
}'''))
edits.append(("concept_source",
    '''    if scroll_no <= 494:
        return "arXiv:2611.23658"
    raise ValueError''',
    '''    if scroll_no <= 494:
        return "arXiv:2611.23658"
    if scroll_no <= 508:
        return "arXiv:2611.25367"
    raise ValueError'''))
edits.append(("claim_tighten",
    '''    "1.1.1/1.1.1/53.1.6": "Paper 035 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}''',
    '''    "1.1.1/1.1.1/53.1.6": "Paper 035 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
    "1.1.1/1.1.1/54.1.1": "Paper 036 delta: Casselman's comparison conjecture proved (Xiao & Yu) -- fourteen concepts (1.2.495-1.2.508), no revision of held concepts, cluster AR founded (representation theory of real reductive groups), no concept by receipt, taken in as a paper of the test's sample (slot 12 of 12, far stratum 3 of 3, closing the sample), its seal committed blind in the quest log",
    "1.1.1/1.1.1/54.1.6": "Paper 036 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}'''))
edits.append(("overrides",
    '''        "1.1.1/1.1.1/53.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-23 (the paper read entire in HTML form at arXiv:2611.23658v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn' -- no occurrence; the eighteen references read entire; the construction compared against the dated record of Will's work)",''',
    '''        "1.1.1/1.1.1/53.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-23 (the paper read entire in HTML form at arXiv:2611.23658v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn' -- no occurrence; the eighteen references read entire; the construction compared against the dated record of Will's work)",
        "1.1.1/1.1.1/54.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2611.25367v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn' -- no occurrence; the twenty references read entire; the web searched for both authors and their names with phext; Will's Twitter archive searched for both names -- no author found)",'''))
# overrides table entry for 54.1.6 (True/verified) — insert after the 53.1.6 override block's closing, anchored on its evidence-style text is in a different table; find the OVERRIDES entry for 53.1.6
import re
m = re.search(r'"1\.1\.1/1\.1\.1/53\.1\.6": \(\n(.*?)\n    \),\n', src, flags=re.S)
print("override53 found:", bool(m))
if m:
    block = m.group(0)
    newblock = block + '''    "1.1.1/1.1.1/54.1.6": (
        "True",
        "verified",
        "The author check for Paper 036, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML form "
        "and searched (no occurrence of 'phext', 'scroll', "
        "'coordinate addressing', 'Exocortex' or 'Mirrorborn'); "
        "its twenty references read entire (the representation-"
        "theory literature throughout; no phext, CYOA, SBOR or "
        "Mirrorborn source); the web searched for both authors "
        "and for their names with phext (no tie); Will's Twitter "
        "archive searched for both names (no author found); and "
        "the construction compared against the dated record of "
        "Will's work (the paper builds on the dated record it "
        "cites -- Casselman 1989; Hecht & Schmid; Hecht & Taylor; "
        "Li, Liu & Yu 2021; the authors' joint preprints CWYZ26 "
        "and WY26 -- and no term, frame, or construction of "
        "Will's is used, with or without naming). The paper's "
        "acknowledgment records the authors' own statements on "
        "AI assistance, recorded as stated.",
    ),
'''
    edits.append(("override54", block, newblock))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)
open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
