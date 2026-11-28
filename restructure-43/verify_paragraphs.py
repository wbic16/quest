#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #43: grep-verify every
anchored edit's marker sentence in the built phext (after.phext),
print the per-edit table. Markers that repeat across passes are
anchored on this pass's own continuation."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-43/after.phext"))
log = scrolls["1.1.1/1.1.1/1.1.5"]
path = scrolls["1.1.1/1.1.1/1.5.5"]

checks = [
    ("E1 record head", log, "- Pass #43 (2026-11-25; standalone", 1),
    ("E1 weighing (i)", log, "(i) 1.2.917, the faithful\ndepth sample, into 1.2.649, the", 1),
    ("E1 weighing (ii)", log, "(ii) 1.2.908, the failure\npartition, into 1.2.884, the", 1),
    ("E1 weighing (iii)", log, "(iii) 1.2.918, the\ntandem scaling laws, into", 1),
    ("E1 weighing (iv)", log, "(iv) 1.2.909, the\nharvested examination, into", 1),
    ("E1 weighing (v)", log, "(v)\n1.2.903, the co-evolving\nbenchmark, into 1.2.703, the", 1),
    ("E1 splits (pass-own continuation)", log, "of the\nnineteen (1.2.902-1.2.920)", 1),
    ("E1 areas line", log, "State\nmachines stand at 299 (262\nstated, 37 inferred), unchanged", 1),
    ("E1 next trigger", log, "Next restructuring pass\ndue at Paper 095 or 940", 1),
    ("E2 path entry head", path, "Restructuring Pass #43 — run as", 1),
    ("E2 nearest pair named", path, "the faithful depth\nsample against the log-normal", 1),
    ("E2 new NEXT", path, "NEXT: the next restructuring\npass falls due at Paper 095 or\n940 canonical concepts; the\nnext paper is Paper 080;\nquestions stand open at Q356.", 1),
    ("E2 old NEXT removed", path, "falls due before Paper 080", 0),
    ("E2 registry line", path, "stands at 2,120\nentries and 920 concepts,\nunchanged in standing", 1),
]
ok = True
for name, text, marker, want in checks:
    n = text.count(marker)
    status = "ok" if n == want else "FAIL"
    if n != want:
        ok = False
    print(f"{status} {name}: count={n} (want {want})")
# newest-first order in the log: #43 < #42 < #41
i43 = log.find("- Pass #43 (2026-11-25"); i42 = log.find("- Pass #42 (2026-11-25"); i41 = log.find("- Pass #41 (2026-11-25")
order_ok = -1 < i43 < i42 < i41
print(("ok" if order_ok else "FAIL") + f" log order #43<#42<#41: {i43}<{i42}<{i41}")
ok = ok and order_ok
# operative NEXT is the path scroll's last NEXT
last_next = path.rfind("NEXT:")
operative_ok = path[last_next:].startswith("NEXT: the next restructuring")
print(("ok" if operative_ok else "FAIL") + " operative NEXT is the scroll's last NEXT")
ok = ok and operative_ok
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
