#!/usr/bin/env python3
"""Restructuring Pass #50 census: extract named scrolls from the
entering snapshot's bytes, by full phext coordinate."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

SNAP = "/home/hatch/workspace/thirst-quest/restructure-50/before.phext"
scrolls = dict(parse(SNAP))

def short(full):
    # tracker short form: last triple 1.2.1017 style
    parts = full.split("/")
    return parts[2]

by_short = {}
for full, text in scrolls.items():
    by_short[short(full)] = text

want = sys.argv[1:]
for w in want:
    t = by_short.get(w)
    if t is None:
        print(f"===== {w} : NOT FOUND =====")
    else:
        print(f"===== {w} ({len(t)} chars) =====")
        print(t)
