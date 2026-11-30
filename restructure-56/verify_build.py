#!/usr/bin/env python3
"""Pass #56 paragraph rule: grep-verify every anchored edit's marker
sentences in the BUILT phext (after.phext), and print the per-edit
table. A missing marker stops the pass before the solver leg."""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/workspace/phext"))
from parse_phext import parse  # noqa: E402

D = os.path.expanduser("~/workspace/thirst-quest/restructure-56")
after = dict(parse(os.path.join(D, "after.phext")))
before = dict(parse(os.path.join(D, "before.phext")))

def short(full):
    return full.split("/")[2]

by_short_after = {short(k): v for k, v in after.items()}
by_short_before = {short(k): v for k, v in before.items()}

rec = by_short_after["1.1.5"]
path = by_short_after["1.5.5"]
rec_before = by_short_before["1.1.5"]
path_before = by_short_before["1.5.5"]

MARKERS = [
    ("E1 record head", rec, "- Pass #56 (2026-11-28; standalone pass — no"),
    ("E1 weighing (i)", rec, "(i) 1.2.1196, the truncated Hermite"),
    ("E1 weighing (ii)", rec, "(ii) 1.2.1193, the worst-case FDR, into"),
    ("E1 weighing (iii)", rec, "(iii) 1.2.1195, the dimension-free bound,"),
    ("E1 weighing (iv)", rec, "(iv) 1.2.1196, the truncated Hermite"),
    ("E1 weighing (v)", rec, "(v) 1.2.1198, the dyadic threshold ladder,"),
    ("E1 considered-block", rec, "Considered and not weighed, each with its"),
    ("E1 884 re-weigh", rec, "The declined split of\n1.2.884 was re-weighed"),
    ("E1 areas audit", rec, "Areas audit, on the rule 16 audit:"),
    ("E1 tally line", rec, "True 691 (455 stipulated, 236\nverified), Unknown 1,954 (1,767 attributed,"),
    ("E1 trigger close", rec, "Next\nrestructuring pass due at Paper 130 or 1240\ncanonical concepts."),
    ("E1 Pass #55 record follows", rec, "- Pass #55 (2026-11-26; standalone pass — no"),
    ("E2 path entry head", path, "Restructuring Pass #56 — run as its own"),
    ("E2 audit line", path, "no repair was\nrequired."),
    ("E2 NEXT block", path, "NEXT: the next restructuring pass\n(Pass #57) stands due at Paper 130"),
    ("E2 NEXT close", path, "questions stand open\nat Q488."),
]

fails = 0
for name, text, marker in MARKERS:
    ok = marker in text
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {marker[:60]!r}")
    fails += 0 if ok else 1

# Negative checks: the old NEXT block must be gone from the path; the
# Pass #56 record must NOT have been in the before state.
neg = [
    ("old NEXT (Pass #56 due) absent from path", "(Pass #56) stands due — the" not in path),
    ("record absent before", "- Pass #56 (2026-11-28" not in rec_before),
    ("path entry absent before", "Restructuring Pass #56 — run as its own" not in path_before),
    ("record precedes Pass #55 record", rec.index("- Pass #56 (2026-11-28") < rec.index("- Pass #55 (2026-11-26")),
]
for name, ok in neg:
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
    fails += 0 if ok else 1

print(f"\nparagraph rule: {len(MARKERS) + len(neg) - fails}/{len(MARKERS) + len(neg)} PASS")
sys.exit(1 if fails else 0)
