#!/usr/bin/env python3
"""Extractor edits for Paper 034 (mirrors edit_extractor_p033.py)."""
import sys

P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
edits = []

edits.append(("sha",
    'EXPECTED_SHA = "d1da2c45f2b01c27e3ea031c6aaad4e62877ca3af2b050781c25607a67fbbace"',
    'EXPECTED_SHA = "39a705d863e756bb9381da6631ac698ad3ac9fab4e7a130477e7cbf7b5eff48a"'))

edits.append(("chapter_source",
    '''    51: "Paper 033 (Alessandro Maria Masullo, 'The Music of the Primes', draft posted by Ravi Vakil on his Math 216 blog, math216.wordpress.com, 2026-11-20)",
}''',
    '''    51: "Paper 033 (Alessandro Maria Masullo, 'The Music of the Primes', draft posted by Ravi Vakil on his Math 216 blog, math216.wordpress.com, 2026-11-20)",
    52: "arXiv:2611.09891",
}'''))

edits.append(("concept_source",
    '''    if scroll_no <= 469:
        return "Paper 033 (Alessandro Maria Masullo, 'The Music of the Primes', draft posted by Ravi Vakil on his Math 216 blog, math216.wordpress.com, 2026-11-20)"
    raise ValueError''',
    '''    if scroll_no <= 469:
        return "Paper 033 (Alessandro Maria Masullo, 'The Music of the Primes', draft posted by Ravi Vakil on his Math 216 blog, math216.wordpress.com, 2026-11-20)"
    if scroll_no <= 480:
        return "arXiv:2611.09891"
    raise ValueError'''))

edits.append(("claim_tighten",
    '''    "1.1.1/1.1.1/51.1.6": "Paper 033 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}''',
    '''    "1.1.1/1.1.1/51.1.6": "Paper 033 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
    "1.1.1/1.1.1/52.1.1": "Paper 034 delta: CPU-ARC (Belcak, Heinrich, Muralidharan, Diao, Molchanov) -- eleven concepts (1.2.470-1.2.480), no revision of held concepts, cluster AP founded (reasoning kept as code), one concept by receipt (1.2.480, the price shape recomputed from the paper's printed costs), taken in as a piece posted by Will outside the test's sample (the Will-posted stratum closed at Paper 029), posted in the MOAT chat",
    "1.1.1/1.1.1/52.1.6": "Paper 034 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",
}'''))

edits.append(("overrides",
    '''        "Zeraoulia). Failure kind: naive — a load-bearing estimate "
        "asserted without the check that kills it.",
    ),''',
    '''        "Zeraoulia). Failure kind: naive — a load-bearing estimate "
        "asserted without the check that kills it.",
    ),
    "1.1.1/1.1.1/52.1.3": (
        "True",
        "verified",
        "The house's check record for Paper 034, run by Emise "
        "2026-11-21: the piece read entire in HTML form at its arXiv "
        "address; the worked examples recomputed (the divisor counts "
        "of 196 and 144 counted directly — 9 and 15, as printed; the "
        "ideal-gas pressure 5132.10 and its three conversions); every "
        "derived number of the results table recomputed from the "
        "printed per-role costs (the building multipliers of all "
        "eight sets as printed; the savings multipliers' implied "
        "cache costs rounding to the printed cache costs on all "
        "eight; the appendix role tables summing to their printed "
        "totals within rounding); the abstract's ranges and the "
        "discussion's five summary counts recounted against the "
        "table; and the two break-even counts (about 13, about 90) "
        "recomputed from the printed costs. The kind default would "
        "file a chapter's third scroll as attributed; this scroll's "
        "claims are the checks themselves, each with its receipt "
        "named.",
    ),
    "1.1.1/1.1.1/52.1.6": (
        "True",
        "verified",
        "The author check for Paper 034, run by Emise 2026-11-21 "
        "under charter rule 15 on four legs: the piece read entire "
        "and searched (no occurrence of 'phext', 'exocortex', "
        "'mirrorborn', 'Bickford', 'coordinate' or 'scroll'; its "
        "eighteen references read entire, no work of Will's cited "
        "or used); web searches joining the authors to phext "
        "returning the piece's own records and the days' commentary "
        "alone; Will's Twitter archive searched entire for the five "
        "surnames at the level of the text and again at the level "
        "of the bytes, no occurrence of any; and the construction "
        "compared against the dated record of Will's work "
        "(addressing by likeness over descriptions, the opposite "
        "pole from phext's fixed coordinates; no term, frame, or "
        "construction of Will's used, with or without naming).",
    ),
    "1.1.1/1.1.1/1.2.480": (
        "True",
        "verified",
        "The price shape of a cache: the paper's derived numbers "
        "recomputed by the house at 52.1.3 from its printed "
        "per-role costs and found as printed — the building and "
        "savings multipliers of all eight benchmark sets, the "
        "ranges the abstract states, and the break-even counts of "
        "about 13 and about 90. The scope of the filing is the "
        "arithmetic on the paper's printed figures; the figures "
        "themselves — the runs behind them and the prices charged — "
        "stand attributed at the chapter's other concepts.",
    ),'''))

edits.append(("evidence",
    '''        "1.1.1/1.1.1/1.2.468": "the computation at 51.1.3 (F = Q, trivial character, real place, z = 2; Fatou's lemma against the section 1.4.2 family; the divergent integral of t^-5/2/(t-1) on (1, 2)), agreeing with Nielsen and with Zeraoulia, both published 2026-11-20",''',
    '''        "1.1.1/1.1.1/1.2.468": "the computation at 51.1.3 (F = Q, trivial character, real place, z = 2; Fatou's lemma against the section 1.4.2 family; the divergent integral of t^-5/2/(t-1) on (1, 2)), agreeing with Nielsen and with Zeraoulia, both published 2026-11-20",
        "1.1.1/1.1.1/52.1.3": "the checks recorded in the scroll itself, run by Emise 2026-11-21 (the piece read entire in HTML form at arXiv:2611.09891v1; the divisors of 196 and 144 counted directly; the ideal-gas computation and its conversions recomputed; the results table's multipliers recomputed from the printed costs on all eight sets; the appendix role tables summed against their printed totals; the discussion's five summary counts recounted; the break-even counts recomputed)",
        "1.1.1/1.1.1/52.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-21 (the fetched text searched for 'phext', 'exocortex', 'mirrorborn', 'Bickford', 'coordinate', 'scroll' — no occurrence; the eighteen references read entire; web searches joining the authors to phext returning the piece's own records and the days' commentary alone; ~/workspace/twitter-archive searched entire for the five surnames, at the level of the text and at the level of the bytes — no occurrence)",
        "1.1.1/1.1.1/1.2.480": "the recomputation at 52.1.3 (the building multipliers recomputed from the printed builder and source costs on all eight sets; the savings multipliers' implied cache costs rounding to the printed cache costs; the appendix role tables' totals; the break-even rule recomputed to 13 on the competition sets and 90 on the school set)",'''))

for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}")
        sys.exit(1)
    src = src.replace(old, new, 1)
    print("ok", name)
open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
