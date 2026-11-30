#!/usr/bin/env python3
"""Pass #56 census: extract named scrolls / whole chapters from the
entering snapshot's bytes, by short phext coordinate."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

SNAP = "/home/hatch/workspace/thirst-quest/restructure-56/before.phext"
scrolls = dict(parse(SNAP))

def short(full):
    return full.split("/")[2]

by_short = {}
for full, text in scrolls.items():
    by_short[short(full)] = text

mode = sys.argv[1]
if mode == "chapter":
    pref = sys.argv[2] + "."
    for k in sorted(by_short, key=lambda s: [int(x) for x in s.split(".")]):
        if k.startswith(pref):
            print(f"===== {k} ({len(by_short[k])} chars) =====")
            print(by_short[k])
else:
    for w in sys.argv[2:]:
        t = by_short.get(w)
        if t is None:
            print(f"===== {w} : NOT FOUND =====")
        else:
            print(f"===== {w} ({len(t)} chars) =====")
            print(t)
