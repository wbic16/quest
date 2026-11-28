#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #45: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers are taken from this pass's own
wrapped texts (texts/pass45_record.txt, texts/path45_entry.txt),
read from the files' bytes before this script was written."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-45/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #45 (2026-11-25;", 1),
    ("E1 weighing (i)", log, "(i) 1.2.947, Casselman's comparison\ntheorem at the minimal parabolic, into", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.948, the closedness theorem\n(n^k V is closed), into 1.2.504,", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.949, the Casselman-Jacquet\nmodule (the locally nilpotent part),", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.951, the regular-density form\nof the cell's Jacquet module, into", 1),
    ("E1 weighing (v)", log, "(v) 1.2.960, the automatic extension\ntheorems, into 1.2.939, the", 1),
    ("E1 splits", log, "Splits: none — no concept of the\nfifteen (1.2.947-1.2.961) carries two", 1),
    ("E1 areas line", log, "State machines stand at 324\n(287 stated, 37 inferred), unchanged —", 1),
    ("E1 next trigger", log, "Next restructuring pass due at\nPaper 105 or 980 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #45 — run as", 1),
    ("E2 nearest pair named", path, "spaces — the nearest pair the pass\nweighed, one shape in two loci;", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring pass\nfalls due at Paper 105 or 980\ncanonical concepts; the next paper is\nPaper 086; questions stand open at\nQ383.", 1),
    ("E2 old NEXT removed", path, "Restructuring Pass #45 stands", 0),
    ("E2 registry line", path, "registry stands at 2,215 entries and\n961 concepts, unchanged in standing;", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #45 < #44 < #43
i45 = log.find("- Pass #45 (2026-11-25"); i44 = log.find("- Pass #44 (2026-11-25"); i43 = log.find("- Pass #43 (2026-11-25")
order_ok = -1 < i45 < i44 < i43
print(("ok" if order_ok else "FAIL") + f" log order #45<#44<#43: {i45}<{i44}<{i43}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
