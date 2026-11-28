#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #39: every anchored
edit's marker sentences grep-verified in the BUILT phext
(after.phext), per edit, with the old NEXT block's removal
and the log's newest-first order also verified."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-39/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 head", log, "- Pass #39 (2026-11-25; standalone"),
    ("E1 (i)", log, "(i) 1.2.839, distinguishability,"),
    ("E1 (ii)", log, "(ii) 1.2.840, the\ntrained amateur, into 1.2.837, the"),
    ("E1 (iii)", log, "(iii) 1.2.828, the differential"),
    ("E1 (iv)", log, "(iv) 1.2.841, the\nscale-gap law, into 1.2.811, the"),
    ("E1 (v)", log, "(v) 1.2.831, the input contract,"),
    ("E1 splits", log, "Splits: none — no concept of the\nsixteen"),
    ("E1 areas", log, "The standoff companions at 1.5.4\nstand at 84."),
    ("E1 trigger", log, "Next\nrestructuring pass due at Paper\n075 or 860 canonical concepts."),
    ("E2 head", path, "Restructuring Pass #39 — run as"),
    ("E2 nearest", path, "nearest pair the pass weighed;"),
    ("E2 counts", path, "registry stands at 1,933 entries"),
    ("E2 NEXT", path, "NEXT: the next restructuring\npass falls due at Paper 075 or\n860 canonical concepts; questions\nstand open at Q306."),
]
ok = True
for name, text, marker in checks:
    n = text.count(marker)
    print(f"{name:12s} count={n}  {'OK' if n == 1 else 'FAIL'}  {marker[:52]!r}")
    ok = ok and n == 1

gone = path.count("the next paper trigger stands at\nPaper 070")
print(f"{'E2 old NEXT':12s} count={gone}  {'OK' if gone == 0 else 'FAIL'}  (superseded block removed)")
ok = ok and gone == 0

order = log.find("- Pass #39") < log.find("- Pass #38") < log.find("- Pass #37")
print(f"{'E1 order':12s} {'OK' if order else 'FAIL'}  (log newest-first: #39 < #38 < #37)")
ok = ok and order

print("PARAGRAPH RULE:", "ALL MARKERS PRESENT" if ok else "FAILED")
sys.exit(0 if ok else 1)
