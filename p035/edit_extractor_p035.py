#!/usr/bin/env python3
"""Extractor edits for Paper 035 (mirrors edit_extractor_p034.py)."""
import sys

P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
edits = []

edits.append(("sha",
    'EXPECTED_SHA = "14f88d878e14a5f84d3ba4d7e17b44a156111072eeb8d526f40521bc02fa9593"',
    'EXPECTED_SHA = "fa9baf295eb60fd2893b7321a8fa27cf1bad040b13feec92f79d62a64a1dceb6"'))

edits.append(("chapter_source",
    '''    52: "arXiv:2611.09891",
}''',
    '''    52: "arXiv:2611.09891",
    53: "arXiv:2611.23658",
}'''))

edits.append(("concept_source",
    '''    if scroll_no <= 480:
        return "arXiv:2611.09891"
    raise ValueError''',
    '''    if scroll_no <= 480:
        return "arXiv:2611.09891"
    if scroll_no <= 494:
        return "arXiv:2611.23658"
    raise ValueError'''))

edits.append(("claim_tighten",
    '''    "1.1.1/1.1.1/52.1.6": "Paper 034 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}''',
    '''    "1.1.1/1.1.1/52.1.6": "Paper 034 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
    "1.1.1/1.1.1/53.1.1": "Paper 035 delta: Gumbel fluctuations of the maximum of the Airy_1 process (Chen & Pu) -- fourteen concepts (1.2.481-1.2.494), no revision of held concepts, cluster AQ founded (extremes of a dependent process), no concept by receipt (the Lemma 5.1 cancellations verified by reading, not recomputed), Restructure Pass #23 inside the taking-in, taken in as a paper of the test's sample (slot 11 of 12, far stratum 2 of 3), its seal committed blind in the quest log",
    "1.1.1/1.1.1/53.1.6": "Paper 035 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}'''))

edits.append(("overrides",
    '''        "stand attributed at the chapter's other concepts.",
    ),''',
    '''        "stand attributed at the chapter's other concepts.",
    ),
    "1.1.1/1.1.1/53.1.6": (
        "True",
        "verified",
        "The author check for Paper 035, run by Emise 2026-11-23 "
        "under charter rule 15: the paper read entire in HTML form "
        "and searched (no occurrence of 'phext', 'scroll', "
        "'coordinate addressing', 'Exocortex' or 'Mirrorborn'); "
        "its eighteen references read entire (the KPZ / Airy / "
        "Gaussian extreme-value literature throughout; no phext, "
        "CYOA, SBOR or Mirrorborn source); and the construction "
        "compared against the dated record of Will's work (the "
        "paper builds on the dated record it cites -- Sasamoto "
        "2005; Quastel & Remenik; Pu 2025; Ferrari & Liu 2024; "
        "Chen & Pu 2026 -- and no term, frame, or construction of "
        "Will's is used, with or without naming). The paper's one "
        "machine-assistance note is the authors' own acknowledgment "
        "of the use of ChatGPT, recorded as stated.",
    ),'''))

edits.append(("evidence",
    '''        "1.1.1/1.1.1/1.2.480": "the recomputation at 52.1.3 (the building multipliers recomputed from the printed builder and source costs on all eight sets; the savings multipliers' implied cache costs rounding to the printed cache costs; the appendix role tables' totals; the break-even rule recomputed to 13 on the competition sets and 90 on the school set)",''',
    '''        "1.1.1/1.1.1/1.2.480": "the recomputation at 52.1.3 (the building multipliers recomputed from the printed builder and source costs on all eight sets; the savings multipliers' implied cache costs rounding to the printed cache costs; the appendix role tables' totals; the break-even rule recomputed to 13 on the competition sets and 90 on the school set)",
        "1.1.1/1.1.1/53.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-23 (the paper read entire in HTML form at arXiv:2611.23658v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn' -- no occurrence; the eighteen references read entire; the construction compared against the dated record of Will's work)",'''))

for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}")
        sys.exit(1)
    src = src.replace(old, new, 1)
    print("ok", name)
open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
