#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #44: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers are taken from this pass's own
wrapped texts (texts/pass44_record.txt, texts/path44_entry.txt)."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-44/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #44 (2026-11-25;", 1),
    ("E1 weighing (i)", log, "(i) 1.2.931, the smooth\nCasselman-Jacquet functors, into", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.934, surjectivity onto\nthe Casselman-Jacquet quotient,\ninto 1.2.507 — the nearest pair", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.940, the normal\npresentation, into 1.2.508, the", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.927, Pasteur's\nquadrant, into 1.2.518, the task", 1),
    ("E1 weighing (v)", log, "(v) 1.2.922, the physical\nfeasibility gate, into 1.2.519,", 1),
    ("E1 splits (pass-own continuation)", log, "Splits: none — no concept of the\ntwenty-six (1.2.921-1.2.946)", 1),
    ("E1 areas line", log, "State machines\nstand at 315 (278 stated, 37", 1),
    ("E1 next trigger", log, "restructuring pass due at Paper\n100 or 960 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #44 — run as", 1),
    ("E2 nearest pair named", path, "a clause that became a\ntheorem", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring\npass falls due at Paper 100 or\n960 canonical concepts; the next\npaper is Paper 084; questions\nstand open at Q375.", 1),
    ("E2 old NEXT removed", path, "Restructuring Pass #44 stands", 0),
    ("E2 registry line", path, "The registry stands at\n2,182 entries and 946 concepts,", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #44 < #43 < #42
i44 = log.find("- Pass #44 (2026-11-25"); i43 = log.find("- Pass #43 (2026-11-25"); i42 = log.find("- Pass #42 (2026-11-25")
order_ok = -1 < i44 < i43 < i42
print(("ok" if order_ok else "FAIL") + f" log order #44<#43<#42: {i44}<{i43}<{i42}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
