#!/usr/bin/env python3
"""Restructuring Pass #51 paragraph rule: every anchored edit's marker
verified in the built phext (after.phext), per edit, printed as a table."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-51/after.phext"))
def short(full): return full.split("/")[2]
by = {short(k): v for k, v in scrolls.items()}
rec = by["1.1.5"]
path = by["1.5.5"]

checks = [
    ("E1 record head present once in 1.1.5", rec.count("- Pass #51 (2026-11-25; standalone") == 1),
    ("E1 record ahead of Pass #50 record", rec.find("- Pass #51 (2026-11-25; standalone") < rec.find("- Pass #50 (2026-11-25; standalone")),
    ("E1 (i) marker", "(i) 1.2.1074, finite generation" in rec),
    ("E1 (v) marker", "(v) 1.2.1080, Levi decompositions" in rec),
    ("E1 area-repair marker", "Area repair, on the rule 16 audit:" in rec),
    ("E1 closing trigger", "or 1100 canonical concepts." in rec),
    ("E2a entry 27 head exactly once", path.count("27. Paper 097 (Chapter 115) —") == 1),
    ("E2a entry 28 head exactly once", path.count("28. Paper 098 (Chapter 116) —") == 1),
    ("E2a entry order 26<27<28<29",
        path.find("26. Paper 096 (Chapter 114) —") < path.find("27. Paper 097 (Chapter 115) —")
        < path.find("28. Paper 098 (Chapter 116) —") < path.find("29. Paper 099 (Chapter 117) —")),
    ("E2a entry 27 counts marker", "Four concepts (1.2.1070-" in path),
    ("E2a entry 28 counts marker", "Two concepts\n(1.2.1074-1.2.1075)" in path),
    ("E2a entry 29 head still exactly once", path.count("29. Paper 099 (Chapter 117) —") == 1),
    ("E2b old NEXT block gone", "NEXT: the next restructuring pass (Pass #51) falls due before Paper 100" not in path),
    ("E2b pass entry present", "Restructuring Pass #51 — run as its" in path),
    ("E2b new NEXT present", "Pass #52) falls due at\nPaper 130 or 1,100 canonical" in path),
    ("E2b NEXT is the path's last block", path.rstrip().endswith("open at Q452.")),
]
fails = 0
for name, ok in checks:
    print(("PASS" if ok else "FAIL"), "-", name)
    fails += (not ok)
print(f"{len(checks) - fails}/{len(checks)} PASS")
sys.exit(1 if fails else 0)
