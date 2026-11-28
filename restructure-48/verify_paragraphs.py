#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #48: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers are taken from this pass's own
wrapped texts (texts/pass48_record.txt, texts/path48_entry.txt),
read from the files' bytes before this script was written."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-48/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #48 (2026-11-25;", 1),
    ("E1 weighing (i)", log, "(i) 1.2.1008, Casselman's comparison\ntheorem at a minimal parabolic, into", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.1012, the principal-series\nreduction, into 1.2.947, Casselman's", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.1009, the two canonical\nglobalizations, into 1.2.500, the", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.1019, the minimal\nglobalization, the book's form, into", 1),
    ("E1 weighing (v)", log, "(v) 1.2.1022, moderate growth and\nthe category HF^mod(G), into", 1),
    ("E1 splits", log, "Splits: none — no concept of the\neighteen filed by Papers 090-091 is", 1),
    ("E1 areas line", log, "State machines stand at 351 (314\nstated, 37 inferred), unchanged", 1),
    ("E1 next trigger", log, "Next\nrestructuring pass due at Paper 120\nor 1040 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #48 — run as", 1),
    ("E2 nearest pair named", path, "Casselman's comparison theorem at a\nminimal parabolic against", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring pass\nfalls due at Paper 120 or 1040\ncanonical concepts; the next paper is\nPaper 092; questions stand open at\nQ412.", 1),
    ("E2 old NEXT removed", path, "Restructuring Pass #48 stands due", 0),
    ("E2 registry line", path, "at 2,333 entries and 1,025\nconcepts, unchanged in standing;", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #48 < #47 < #46
i48 = log.find("- Pass #48 (2026-11-25"); i47 = log.find("- Pass #47 (2026-11-25"); i46 = log.find("- Pass #46 (2026-11-25")
order_ok = -1 < i48 < i47 < i46
print(("ok" if order_ok else "FAIL") + f" log order #48<#47<#46: {i48}<{i47}<{i46}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
