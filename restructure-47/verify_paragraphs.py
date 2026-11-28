#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #47: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers are taken from this pass's own
wrapped texts (texts/pass47_record.txt, texts/path47_entry.txt),
read from the files' bytes before this script was written."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-47/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #47 (2026-11-25;", 1),
    ("E1 weighing (i)", log, "(i) 1.2.998, the transversal degree\nfiltration of T(Y, E), into 1.2.952,", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.1000, the Bruhat filtration\nof the smooth principal series, into", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.999, the stratification\nfiltration and its graded object,", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.1001, the graded pieces over\na Bruhat cell, into 1.2.964, the", 1),
    ("E1 weighing (v)", log, "(v) 1.2.985, the four canonical\nglobalizations, into 1.2.500, the", 1),
    ("E1 splits", log, "Splits: none — no concept of the\ntwenty-three (1.2.985-1.2.1007)", 1),
    ("E1 areas line", log, "State machines stand at 346 (309\nstated, 37 inferred), unchanged", 1),
    ("E1 next trigger", log, "Next\nrestructuring pass due at Paper 115\nor 1020 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #47 — run as", 1),
    ("E2 nearest pair named", path, "T(Y, E) against the transversal\ndegree filtration of the cell in", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring pass\nfalls due at Paper 115 or 1020\ncanonical concepts; the next paper is\nPaper 090; questions stand open at\nQ402.", 1),
    ("E2 old NEXT removed", path, "Restructuring Pass #47 stands", 0),
    ("E2 registry line", path, "at 2,297 entries and 1,007 concepts,\nunchanged in standing;", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #47 < #46 < #45
i47 = log.find("- Pass #47 (2026-11-25"); i46 = log.find("- Pass #46 (2026-11-25"); i45 = log.find("- Pass #45 (2026-11-25")
order_ok = -1 < i47 < i46 < i45
print(("ok" if order_ok else "FAIL") + f" log order #47<#46<#45: {i47}<{i46}<{i45}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
