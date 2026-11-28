#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #46: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers are taken from this pass's own
wrapped texts (texts/pass46_record.txt, texts/path46_entry.txt),
read from the files' bytes before this script was written."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-46/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #46 (2026-11-25;", 1),
    ("E1 weighing (i)", log, "(i) 1.2.962, the generalized Jacquet\nmodules, into 1.2.949, the", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.963, the Bruhat filtration\nby support, into 1.2.505, the smooth", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.966, the deformation and\npole removal, into 1.2.945, pole", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.983, the filtration of\nsupported generalized sections, into", 1),
    ("E1 weighing (v)", log, "(v) 1.2.973, the polynomial-density\ncharacterization, into 1.2.951, the", 1),
    ("E1 splits", log, "Splits: none — no concept of the\ntwenty-three (1.2.962-1.2.984)", 1),
    ("E1 areas line", log, "State machines stand\nat 335 (298 stated, 37 inferred),", 1),
    ("E1 next trigger", log, "Next\nrestructuring pass due at Paper 110\nor 1000 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #46 — run as", 1),
    ("E2 nearest pair named", path, "itself — the nearest pair the pass\nweighed, one name in two seats, kept", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring pass\nfalls due at Paper 110 or 1000\ncanonical concepts; the next paper is\nPaper 088; questions stand open at\nQ393.", 1),
    ("E2 old NEXT removed", path, "Restructuring Pass #46 stands", 0),
    ("E2 registry line", path, "at 2,256 entries and 984 concepts,\nunchanged in standing;", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #46 < #45 < #44
i46 = log.find("- Pass #46 (2026-11-25"); i45 = log.find("- Pass #45 (2026-11-25"); i44 = log.find("- Pass #44 (2026-11-25")
order_ok = -1 < i46 < i45 < i44
print(("ok" if order_ok else "FAIL") + f" log order #46<#45<#44: {i46}<{i45}<{i44}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
