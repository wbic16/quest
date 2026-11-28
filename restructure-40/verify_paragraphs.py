#!/usr/bin/env python3
"""Paragraph rule for Restructuring Pass #40: every anchored
edit's marker sentence must stand in the built phext, at the
expected count. A missing marker stops the pass before the
solver leg."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

scrolls = dict(parse("/home/hatch/workspace/research-tracker/research.phext"))
whole = "\n".join(scrolls.values())
s115 = scrolls["1.1.1/1.1.1/1.1.5"]
s155 = scrolls["1.1.1/1.1.1/1.5.5"]

# (label, haystack, marker, expected_count)
CHECKS = [
    ("E1 record head", s115,
     "- Pass #40 (2026-11-25; standalone\npass — no taking-in; concept-count\ntrigger — 860 canonical concepts", 1),
    ("E1 order #40<#39<#38", s115, "ORDER", None),  # special-cased below
    ("E1 (i) executed verdict", s115,
     "(i) 1.2.854, the executed verdict,\ninto 1.2.828, the differential", 1),
    ("E1 (i) grounds", s115,
     "One verdict is defined by\nthe presence of a reference\nimplementation; the other by its\nabsence.", 1),
    ("E1 (ii) missing potential", s115,
     "(ii) 1.2.845, the\nmissing potential, into 1.2.801,", 1),
    ("E1 (ii) grounds", s115,
     "filing the limit inside the claim\nit limits would demote it", 1),
    ("E1 (iii) self-guidance", s115,
     "(iii)\n1.2.852, self-guidance, into\n1.2.800, classifier-free guidance:", 1),
    ("E1 (iv) hand-written examination", s115,
     "(iv)\n1.2.856, the hand-written\nexamination, into 1.2.826, the", 1),
    ("E1 (iv) grounds", s115,
     "One\ncuts; the other writes.", 1),
    ("E1 (v) negative term", s115,
     "(v) 1.2.846, the negative term,\ninto 1.2.800, classifier-free", 1),
    ("E1 splits (pass-specific anchor)", s115,
     "no concept of the seventeen\n(1.2.844-1.2.860) carries two\nclaims that pull apart", 1),
    ("E1 areas + counts", s115,
     "The standoff companions at 1.5.4\nstand at 87. State machines stand\nat 266 (229 stated, 37 inferred),", 1),
    ("E1 next trigger", s115,
     "Next\nrestructuring pass due at Paper\n080 or 880 canonical concepts.", 1),
    ("E2 path entry head", s155,
     "Restructuring Pass #40 — run as\nits own pass, no taking-in, on", 1),
    ("E2 path entry merges line", s155,
     "the executed\nverdict against the differential\noracle — the nearest pair the pass\nweighed", 1),
    ("E2 path counts", s155,
     "registry stands at 1,979 entries\nand 860 concepts, unchanged in\nstanding", 1),
    ("E2 new NEXT", s155,
     "NEXT: the next restructuring\npass falls due at Paper 080 or\n880 canonical concepts; questions\nstand open at Q318.", 1),
    ("E2 old NEXT removed", s155,
     "860 line set by Pass #39, and the\nrestructure runs as its own pass;", 0),
    ("whole: operative NEXT is the scroll's last NEXT", s155, "LASTNEXT", None),  # special-cased below
]

fails = 0
for label, hay, marker, want in CHECKS:
    if marker == "ORDER":
        i40 = hay.find("- Pass #40 (2026-11-25")
        i39 = hay.find("- Pass #39 (2026-11-25")
        i38 = hay.find("- Pass #38 (2026-11-25")
        ok = 0 <= i40 < i39 < i38
        print(f"{'ok ' if ok else 'FAIL'} {label}: #40@{i40} < #39@{i39} < #38@{i38}")
        fails += 0 if ok else 1
        continue
    if marker == "LASTNEXT":
        last = hay.rfind("NEXT:")
        tail = hay[last:last + 120]
        ok = ("Paper 080 or" in tail and hay.rstrip().endswith("stand open at Q318.")
              and hay.count("NEXT:") == 6)  # 5 historical (Papers 024-035 era) + this one
        print(f"{'ok ' if ok else 'FAIL'} {label}: last NEXT at {last}, total NEXT: {hay.count('NEXT:')}")
        fails += 0 if ok else 1
        continue
    got = hay.count(marker)
    ok = got == want
    print(f"{'ok ' if ok else 'FAIL'} {label}: count {got}, want {want}")
    fails += 0 if ok else 1

print(f"\n{len(CHECKS) - fails}/{len(CHECKS)} markers as expected")
sys.exit(1 if fails else 0)
