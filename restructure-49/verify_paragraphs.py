#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #49: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers are taken from this pass's own
wrapped texts (texts/pass49_record.txt, texts/path49_entry.txt),
read from the files' bytes before this script was written."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-49/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #49 (2026-11-25;", 1),
    ("E1 weighing (i)", log, "(i) 1.2.1034, moderate growth, the\npaper's form, into 1.2.1022, moderate", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.1035, the Harish-Chandra\nrepresentation of G, into 1.2.496,", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.1042, the main theorem —\nevery Harish-Chandra module is", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.1037, the n-adic completion\nand its dual, into 1.2.507, the", 1),
    ("E1 weighing (v)", log, "(v) 1.2.1041, regularity, into\n1.2.1020, goodness: the two", 1),
    ("E1 splits", log, "Splits: none — no concept of the\neleven filed by Paper 093 is one", 1),
    ("E1 areas line", log, "State machines stand at 356 (319\nstated, 37 inferred), unchanged", 1),
    ("E1 next trigger", log, "Next\nrestructuring pass due at Paper 125\nor 1060 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #49 — run as", 1),
    ("E2 nearest pair named", path, "moderate growth, the paper's form,\nagainst moderate growth and the", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring pass\nfalls due at Paper 125 or 1060\ncanonical concepts; the next paper is\nPaper 094; questions stand open at\nQ422.", 1),
    ("E2 old NEXT removed", path, "(Pass #49) falls due before Paper", 0),
    ("E2 registry line", path, "stands at 2,370 entries\nand 1,044 concepts, unchanged in", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #49 < #48 < #47
i49 = log.find("- Pass #49 (2026-11-25"); i48 = log.find("- Pass #48 (2026-11-25"); i47 = log.find("- Pass #47 (2026-11-25")
order_ok = -1 < i49 < i48 < i47
print(("ok" if order_ok else "FAIL") + f" log order #49<#48<#47: {i49}<{i48}<{i47}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
