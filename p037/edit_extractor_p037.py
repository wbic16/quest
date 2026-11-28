#!/usr/bin/env python3
"""Extractor edits for Paper 037 (mirrors edit_extractor_p036.py)."""
import sys, re
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
SRC55 = "SciNet dataset (Alamos & Althoff 2026, github.com/lukasalthoff/scinet)"
edits = []
edits.append(("sha",
    'EXPECTED_SHA = "9debd6a63e0d21bc2eb1abdb82f72da6a2c7489a16685151e4113553a277e284"',
    'EXPECTED_SHA = "17875aec7879061339c2e5f1b452163a5a823ef7a2ddc9e5713c183439ad99ab"'))
edits.append(("chapter_source",
    '''    54: "arXiv:2611.25367",
}''',
    f'''    54: "arXiv:2611.25367",
    55: "{SRC55}",
}}'''))
edits.append(("concept_source",
    '''    if scroll_no <= 508:
        return "arXiv:2611.25367"
    raise ValueError''',
    f'''    if scroll_no <= 508:
        return "arXiv:2611.25367"
    if scroll_no <= 522:
        return "{SRC55}"
    raise ValueError'''))
edits.append(("claim_tighten",
    '''    "1.1.1/1.1.1/54.1.6": "Paper 036 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}''',
    '''    "1.1.1/1.1.1/54.1.6": "Paper 036 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
    "1.1.1/1.1.1/55.1.1": "Paper 037 delta: SciNet, the anatomy of science (Alamos & Althoff) -- fourteen concepts (1.2.509-1.2.522), no revision of held concepts, cluster AS founded (the anatomy of research work), one claim by receipt (the house verification of the release's headline arithmetic at 55.1.3), a Will-posted taking-in outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/55.1.3": "Paper 037 house verification: the release's headline arithmetic checked against its own data files by Emise's counts of 2026-11-24 (7,262 tasks; 30/134/321/6,777 by level; 6 domains, 34 fields, 318 subfields; 140 work activities; 26,803 ratings; 90,583 substeps streamed and counted; 43,458 researcher rows)",
    "1.1.1/1.1.1/55.1.6": "Paper 037 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}'''))
edits.append(("override_evidence",
    '''        "1.1.1/1.1.1/54.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2611.25367v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn' -- no occurrence; the twenty references read entire; the web searched for both authors and their names with phext; Will's Twitter archive searched for both names -- no author found)",''',
    '''        "1.1.1/1.1.1/54.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2611.25367v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn' -- no occurrence; the twenty references read entire; the web searched for both authors and their names with phext; Will's Twitter archive searched for both names -- no author found)",
        "1.1.1/1.1.1/55.1.3": "Emise's own counts of 2026-11-24 on the data files downloaded from github.com/lukasalthoff/scinet (tasks.csv 7,262 rows, its level column 30 universal / 134 domain / 321 field / 6,777 subfield, 6 domains, 34 fields, 318 subfields, 10 categories; work_activities.csv 140 rows; task_ratings.csv 26,803 rows; task_dimensions.csv 7,262 rows; substeps.csv.gz streamed at 90,583 data rows; researchers.csv 43,458 rows), recorded at 55.1.3 of the built phext",
        "1.1.1/1.1.1/55.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the repository's six documentation files and the site's text read entire and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence, in the documents or the data files; the web searched for both authors and their names with phext -- no tie; Will's Twitter archive of 2026-11-21 searched for both names -- neither author found, the only matches on the second name being the place Los Alamos; the construction compared against the dated record of Will's work)",'''))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)
# OVERRIDES entries for 55.1.3 and 55.1.6, inserted after the 54.1.6 block
m = re.search(r'"1\.1\.1/1\.1\.1/54\.1\.6": \(\n(.*?)\n    \),\n', src, flags=re.S)
print("override54 found:", bool(m))
if not m:
    sys.exit(1)
block = m.group(0)
newblock = block + '''    "1.1.1/1.1.1/55.1.3": (
        "True",
        "verified",
        "The house verification for Paper 037, run by Emise "
        "2026-11-24: the release's data files downloaded from "
        "the repository and counted (tasks.csv 7,262 rows; level "
        "column 30/134/321/6,777; 6 domains, 34 fields, 318 "
        "subfields, 10 categories; work_activities.csv 140 rows; "
        "task_ratings.csv 26,803 rows; task_dimensions.csv 7,262 "
        "rows; substeps.csv.gz streamed at 90,583 data rows; "
        "researchers.csv 43,458 rows) -- every headline count of "
        "the release exact against its own files, as recorded at "
        "55.1.3.",
    ),
    "1.1.1/1.1.1/55.1.6": (
        "True",
        "verified",
        "The author check for Paper 037, run by Emise 2026-11-24 "
        "under charter rule 15: the repository's documentation "
        "and the site's text read entire and searched (no "
        "occurrence of 'phext', 'scroll', 'coordinate "
        "addressing', 'Exocortex', 'Mirrorborn', 'CYOA' or "
        "'SBOR', in the documents or the released data files); "
        "the web searched for both authors and for their names "
        "with phext (no tie; their public record is economics); "
        "Will's Twitter archive (download of 2026-11-21) searched "
        "for both names (neither author found); and the "
        "construction compared against the dated record of "
        "Will's work (SciNet descends from O*NET, OpenAlex, and "
        "the cited RL feasibility index -- no term, frame, or "
        "construction of Will's is used, with or without naming).",
    ),
'''
src = src.replace(block, newblock, 1); print("ok overrides55")
open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
