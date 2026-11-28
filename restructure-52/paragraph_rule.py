#!/usr/bin/env python3
"""Restructuring Pass #52 paragraph rule: every anchored edit's marker
verified in the built phext (after.phext), per edit, printed as a table."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-52/after.phext"))
def short(full): return full.split("/")[2]
by = {short(k): v for k, v in scrolls.items()}
rec = by["1.1.5"]
path = by["1.5.5"]

checks = [
    ("E1 record head present once in 1.1.5", rec.count("- Pass #52 (2026-11-25; standalone") == 1),
    ("E1 record ahead of Pass #51 record", rec.find("- Pass #52 (2026-11-25; standalone") < rec.find("- Pass #51 (2026-11-25; standalone")),
    ("E1 (i) marker", "(i) 1.2.1090, the comparison" in rec),
    ("E1 (ii) marker", "(ii) 1.2.1093, exactness of the" in rec),
    ("E1 (iii) marker", "(iii) 1.2.1096, the twisted Jacquet" in rec),
    ("E1 (iv) marker", "(iv) 1.2.1101, Newman's inequality," in rec),
    ("E1 (v) marker", "(v) 1.2.1105, the first-order law" in rec),
    ("E1 areas-audit marker", "Areas audit, on the rule 16 audit:" in rec),
    ("E1 machines-split observation", "331 stated\nand 37 inferred" in rec),
    ("E1 researchers divergence marker", "1.5.6's count carries 468" in rec),
    ("E1 closing trigger", "or 1120 canonical concepts." in rec),
    ("E2 old NEXT block gone", "NEXT: the next restructuring pass (Pass #52) falls due now" not in path),
    ("E2 pass entry present", "Restructuring Pass #52 — run as its" in path),
    ("E2 entry 30 head still exactly once", path.count("30. Paper 100 (Chapter 118) —") == 1),
    ("E2 entry 31 head still exactly once", path.count("31. Paper 101 (Chapter 119) —") == 1),
    ("E2 entry order 29<30<31<pass entry",
        path.find("29. Paper 099 (Chapter 117) —") < path.find("30. Paper 100 (Chapter 118) —")
        < path.find("31. Paper 101 (Chapter 119) —") < path.find("Restructuring Pass #52 — run as its")),
    ("E2 new NEXT present", "Pass #53) falls due at\nPaper 130 or 1,120 canonical" in path),
    ("E2 NEXT is the path's last block", path.rstrip().endswith("open at Q461.")),
]
fails = 0
for name, ok in checks:
    print(("PASS" if ok else "FAIL"), "-", name)
    fails += (not ok)
print(f"{len(checks) - fails}/{len(checks)} PASS")
sys.exit(1 if fails else 0)
