#!/usr/bin/env python3
"""Paper 038 extractor edits. Mirrors edit_extractor_p037.py."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
SHA_A = "6867f6e862177f196fb848b8108ad803bab7839697d720d5ddb7c220e8622a4f"
src = open(P, encoding="utf-8").read()
edits = []
edits.append(("sha",
    'EXPECTED_SHA = "6ef043a4b9755421c4ccbf3c2b6269616f2bda2f044ad766de6dcfd2ee7eb938"',
    f'EXPECTED_SHA = "{SHA_A}"'))
edits.append(("chapter source",
    '    55: "SciNet dataset (Alamos & Althoff 2026, github.com/lukasalthoff/scinet)",',
    '    55: "SciNet dataset (Alamos & Althoff 2026, github.com/lukasalthoff/scinet)",\n    56: "arXiv:2610.02185",'))
edits.append(("concept source",
    '''    if scroll_no <= 522:
        return "SciNet dataset (Alamos & Althoff 2026, github.com/lukasalthoff/scinet)"''',
    '''    if scroll_no <= 522:
        return "SciNet dataset (Alamos & Althoff 2026, github.com/lukasalthoff/scinet)"
    if scroll_no <= 536:
        return "arXiv:2610.02185"'''))
a = '''    "1.1.1/1.1.1/55.1.6": "Paper 037 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
edits.append(("claim tighten", a, a + '''
    "1.1.1/1.1.1/56.1.1": "Paper 038 delta: Decoding Looped Transformers Better for (Almost) Free (Liu, Zheng, Chen, Dilip, Bai, Jiao, Wang & Zhang) -- fourteen concepts (1.2.523-1.2.536), no revision of held concepts, cluster AT founded (the trajectory as its own reference: contrastive decoding along the recurrence), one claim by receipt (the house check of the paper's internal arithmetic at 56.1.3), a Will-posted taking-in outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/56.1.3": "Paper 038 house check: the paper's printed arithmetic recomputed from its printed tables by Emise on 2026-11-24 (every delta and mean delta of Tables 1(a), 1(b), 3(b) and A6 exact at printed precision; Table A7's seven FLOP multipliers exact from their head and coda shares; Table A9's six half-depth fractions and removed shares consistent at printed precision, removed shares 22.5% to 48.2%; Appendix C.1's improvement counts 6 of 10 and 9 of 10 as stated; one tension: Table A5's caption overstates its Looped-Qwen3 MMLU-Pro cell by one displayed unit)",
    "1.1.1/1.1.1/56.1.6": "Paper 038 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''))
a = '''        "1.1.1/1.1.1/55.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the repository's six documentation files and the site's text read entire and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence, in the documents or the data files; the web searched for both authors and their names with phext -- no tie; Will's Twitter archive of 2026-11-21 searched for both names -- neither author found, the only matches on the second name being the place Los Alamos; the construction compared against the dated record of Will's work)",'''
edits.append(("evidence", a, a + '''
        "1.1.1/1.1.1/56.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (the check script and its run record kept with the taking-in: every printed delta and mean delta of Tables 1(a), 1(b), 3(b) and A6 recomputed from the printed cells, all exact at printed precision; Table A7's seven FLOP multipliers recomputed from their head and coda shares, all exact; Table A9's six fraction/removal pairs consistent within the printed rounding grain; Appendix C.1's row counts 6/10 and 9/10 as stated; the conclusion's five-to-seven range read against Table 1(a)), recorded at 56.1.3 of the built phext",
        "1.1.1/1.1.1/56.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2610.02185v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence; its forty-four references read with it; the web searched for the authors and their names with phext; Will's Twitter archive of 2026-11-21 searched for all eight names -- no author found)",'''))
a = '''    "1.1.1/1.1.1/55.1.6": (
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
    ),'''
edits.append(("overrides", a, a + '''
    "1.1.1/1.1.1/56.1.3": (
        "True",
        "verified",
        "The house check for Paper 038, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables (every delta and mean delta of Tables "
        "1(a), 1(b), 3(b) and A6 exact at printed precision; "
        "Table A7's seven FLOP multipliers exact from their head "
        "and coda shares; Table A9's half-depth fractions 0.52 "
        "to 0.78 with removed shares 22.5% to 48.2%, as the "
        "abstract states; Appendix C.1's counts 6/10 and 9/10 as "
        "stated) -- the paper's claims agree with its tables at "
        "every point checked, bar the one caption overstatement "
        "recorded at 56.1.4, as recorded at 56.1.3.",
    ),
    "1.1.1/1.1.1/56.1.6": (
        "True",
        "verified",
        "The author check for Paper 038, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and searched (no occurrence of 'phext', 'scroll', "
        "'coordinate addressing', 'Exocortex', 'Mirrorborn', "
        "'CYOA' or 'SBOR'); its forty-four references read with "
        "it; the web searched for the authors and for their "
        "names with phext (no tie; their public record is "
        "machine learning research); Will's Twitter archive "
        "(download of 2026-11-21) searched for all eight names "
        "(no author found); and the construction compared "
        "against the dated record of Will's work (the paper "
        "descends from contrastive decoding, Li et al. 2023, and "
        "the looped Transformer line it cites -- no term, frame, "
        "or construction of Will's is used, with or without "
        "naming).",
    ),'''))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
