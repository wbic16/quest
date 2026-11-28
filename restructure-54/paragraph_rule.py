#!/usr/bin/env python3
"""Pass #54 paragraph rule: every marker drawn from the pass's own
texts (flattened basis) must occur exactly once in its target scroll
of the built phext; and the before->after scroll diff must be exactly
the two edited scrolls (1.1.5, 1.5.5)."""
import re, sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

R = "/home/hatch/workspace/thirst-quest/restructure-54"
before = dict(parse(f"{R}/before.phext"))
after = dict(parse(f"{R}/after.phext"))

def short(full):
    return full.split("/")[2]

b = {short(k): v for k, v in before.items()}
a = {short(k): v for k, v in after.items()}

changed = sorted(s for s in b if b[s] != a.get(s))
added = sorted(s for s in a if s not in b)
removed = sorted(s for s in b if s not in a)
print("changed scrolls:", changed)
print("added:", added, "removed:", removed)
assert changed == ["1.1.5", "1.5.5"] and not added and not removed

def flat(t):
    return re.sub(r"\s+", " ", t)

record = open(f"{R}/texts/pass54_record.txt", encoding="utf-8").read()
entry = open(f"{R}/texts/pass54_path_entry.txt", encoding="utf-8").read()

markers = [
    ("1.1.5", "- Pass #54 (2026-11-26; standalone pass"),
    ("1.1.5", "(i) 1.2.1133, the gravitational clock, into 1.2.1132"),
    ("1.1.5", "An instrument defined on a space is not the space."),
    ("1.1.5", "(ii) 1.2.1140, finite-dimensionality of the causal diamond"),
    ("1.1.5", "A theorem proved by spending an instrument is not the instrument."),
    ("1.1.5", "(iii) 1.2.1137, the type I factor, into 1.2.1136"),
    ("1.1.5", "(iv) 1.2.1141, the Lorentzian trace entropy, into 1.2.1134"),
    ("1.1.5", "The lever is not the reading."),
    ("1.1.5", "(v) 1.2.1136, the algebra of observables from action deformations, into 1.2.1034, moderate growth"),
    ("1.1.5", "Areas audit, on the rule 16 audit: no defect found"),
    ("1.1.5", "The falsifier is narrowed on the record"),
    ("1.1.5", "Next restructuring pass due at Paper 130 or 1160 canonical concepts."),
    ("1.5.5", "Restructuring Pass #54 — run as its own pass"),
    ("1.5.5", "the theorem against its counting device"),
    ("1.5.5", "a hand recount of the entries standing at Paper 101 suffices to settle it"),
    ("1.5.5", "NEXT: the next restructuring pass (Pass #55) falls due at Paper 130 or 1,160 canonical concepts"),
]
fails = 0
for scroll, m in markers:
    n = flat(a[scroll]).count(flat(m))
    status = "PASS" if n == 1 else "FAIL"
    if n != 1:
        fails += 1
    print(f"{status} x{n} [{scroll}] {m[:70]}")
print(f"paragraph rule: {len(markers)-fails}/{len(markers)} PASS")
assert fails == 0
