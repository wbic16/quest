#!/usr/bin/env python3
"""Extractor edits for Paper 041. Mirrors edit_extractor_p040.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "7c3b5de7154bf7de197ef546c194a2b68c5d60af4e979e4c6a8812b2df60b8e7"',
    'EXPECTED_SHA = "4092c450508f4ca7c8faab0b0ea47d455ec63ef6453838d82eb3af0dbe95c769"',
    "sha")
rep('    58: "arXiv:2605.23872",',
    '    58: "arXiv:2605.23872",\n    59: "Paper 041 (Alperen Keles, \'Ephyra: A New Agentic Property-Based Testing Library\', Datadog engineering blog, datadoghq.com/blog/ai/agentic-property-based-testing-with-ephyra, 2026-11-24; companion paper arXiv:2611.23282)",',
    "chapter source")
rep('''    if scroll_no <= 560:
        return "arXiv:2605.23872"''',
    '''    if scroll_no <= 560:
        return "arXiv:2605.23872"
    if scroll_no <= 574:
        return "Paper 041 (Keles, Datadog blog 2026-11-24; arXiv:2611.23282)"''',
    "concept source")

ov59_13 = '''    "1.1.1/1.1.1/59.1.3": (
        "True",
        "verified",
        "The house check for Paper 041, run by Emise 2026-11-24: "
        "the work's public record verified against the upstream "
        "reports themselves (leanprover/lean4 issue 16198 read "
        "entire -- the matcher compares literal expressions, so "
        "#eval, compiled code and the kernel agree on the wrong "
        "result; the tracker record shows it closed 2026-11-03, "
        "the day after filing; the SQLite forum thread "
        "9d039d4ca7 read entire -- drh confirmed and root-caused "
        "the bug the same day, dating it to at least February "
        "2014, fixed by a check-in that day; ocaml/ocaml issue "
        "15185 read -- crashes on 5.4.1 and 4.14.4 where the "
        "manual promises Match_failure, closed 2026-10-28; "
        "PostgreSQL BUG #19758 read entire -- the copyObject "
        "doubling mechanism and the depth-20 measurements as "
        "reported, the blog's ~100 GB point consistent under "
        "the report's doubling law) and the companion paper's "
        "arithmetic recomputed (open-loop 167, closed-loop 80, "
        "appendix decomposition 349 all exact; Table 1 dollars "
        "off by one in the rounding grain; the repository's "
        "case-study table counted at 26 systems and its Lean "
        "index at 25 bugs) -- as recorded at 59.1.3.",
    ),
'''
ov59_16 = '''    "1.1.1/1.1.1/59.1.6": (
        "True",
        "verified",
        "The author check for Paper 041, run by Emise 2026-11-24 "
        "under charter rule 15: the blog read entire and "
        "mechanically searched (no occurrence of 'phext'); the "
        "companion paper read entire in HTML form and searched "
        "(no 'phext', no 'Exocortex'); its forty references read "
        "with it; the web searched for the author and for his "
        "name with phext (no tie; his public record is "
        "property-based-testing research at Datadog); Will's "
        "Twitter archive (download of 2026-11-21) searched for "
        "the author and the work (no author found; the only "
        "'Keles' substrings belong to Vladimir Keleshev); and "
        "the construction compared against the dated record of "
        "Will's work (the paper descends from QuickCheck and the "
        "author's own programmable-PBT line, all cited -- no "
        "term, frame, or construction of Will's is used, with "
        "or without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov59_13 + ov59_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct58_16 = '''    "1.1.1/1.1.1/58.1.6": "Paper 040 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
ct_new = '''
    "1.1.1/1.1.1/59.1.1": "Paper 041 delta: Ephyra -- agentic property-based testing (Keles; Datadog blog, companion paper arXiv:2611.23282) -- fourteen concepts (1.2.561-1.2.574), no revision of held concepts, cluster AU founded (the generator as the optimized artifact), one foundation (property-based testing, 1.3.370), two claims by receipt (the house verification of the work's public record at 59.1.3; the author check at 59.1.6), a Will-posted taking-in, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/59.1.3": "Paper 041 house check: the work's public record verified by Emise on 2026-11-24 (four named upstream reports read entire -- leanprover/lean4 issue 16198, closed the day after filing, its class stated as pattern compilation, not kernel soundness; the SQLite forum thread 9d039d4ca7, confirmed and root-caused by drh the same day, his dating at least February 2014; ocaml/ocaml issue 15185, closed 2026-10-28; PostgreSQL BUG #19758, mechanism and depth-20 measurements as reported; the companion paper's arithmetic recomputed -- open-loop 167, closed-loop 80, appendix decomposition 349 exact, Table 1 dollars off by one in the rounding grain, grand total $330 by both routes; the repository's case-study table counted at 26 systems, its Lean index at 25 bugs (13 fixed, 11 open, 1 reported by others); the blog's totals 535/373/313 not recounted, standing attributed; three named reports not read)",
    "1.1.1/1.1.1/59.1.6": "Paper 041 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",'''
rep(ct58_16, ct58_16 + ct_new, "claim_tighten")

ev58_16 = '''        "1.1.1/1.1.1/58.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2605.23872v1 and searched for 'phext', 'scroll', 'coordinate addressing', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR' -- no occurrence in the work; its 102 references read with it; the web searched for the authors and their names with phext; Will's Twitter archive of 2026-11-21 searched for all five names and the title -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/59.1.3": "Emise's own verification of 2026-11-24 over the work's public record (the four upstream reports read entire at their trackers -- leanprover/lean4 issue 16198 with its API record, the SQLite forum thread 9d039d4ca7, ocaml/ocaml issue 15185 with its API record, PostgreSQL BUG #19758; the repository datadog-labs/ephyra read at its README and case-study table, its Lean bugs index counted entire; the companion paper's printed sums recomputed by script, the check script and its run record kept with the taking-in), recorded at 59.1.3 of the built phext",
        "1.1.1/1.1.1/59.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the blog read entire and mechanically searched for 'phext' -- no occurrence; the companion paper read entire in HTML form at arXiv:2611.23282v1 and searched for 'phext' and 'Exocortex' -- no occurrence; its forty references read with it; the web searched for the author and for his name with phext; Will's Twitter archive of 2026-11-21 searched for the author and the work -- no author found, the only 'Keles' substrings belonging to Vladimir Keleshev)",'''
rep(ev58_16, ev58_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
