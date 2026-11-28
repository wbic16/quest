#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #42: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers that repeat across passes are
anchored on this pass's own continuation."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-42/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #42 (2026-11-25; standalone", 1),
    ("E1 weighing (i)", log, "(i) 1.2.890, the trigger word,", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.896, per-position\nhalting, into 1.2.676, the", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.899, the\nremainder-weighted state, into", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.892, the residue\nrelease, into 1.2.826, the", 1),
    ("E1 weighing (v)", log, "(v) 1.2.889, the twin\nschema, into 1.2.882, the paired", 1),
    ("E1 splits (pass-own continuation)", log, "of the twenty (1.2.882-\n1.2.901)", 1),
    ("E1 areas line", log, "State machines stand at 285 (248\nstated, 37 inferred), unchanged", 1),
    ("E1 next trigger", log, "Next\nrestructuring pass due at Paper\n090 or 920 canonical concepts.", 1),
    ("E2 path entry head", path, "Restructuring Pass #42 — run as", 1),
    ("E2 nearest pair named", path, "the trigger word\nagainst the pivot word — the\nnearest pair the pass weighed", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring\npass falls due at Paper 090 or\n920 canonical concepts; questions\nstand open at Q343.", 1),
    ("E2 old NEXT removed", path, "the restructure runs as its own", 0),
    ("E2 registry line", path, "stands at 2,074 entries and 901\nconcepts, unchanged in standing", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #42 < #41 < #40
i42 = log.find("- Pass #42 (2026-11-25"); i41 = log.find("- Pass #41 (2026-11-25"); i40 = log.find("- Pass #40 (2026-11-25")
order_ok = -1 < i42 < i41 < i40
print(("ok" if order_ok else "FAIL") + f" log order #42<#41<#40: {i42}<{i41}<{i40}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
