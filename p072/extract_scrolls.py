#!/usr/bin/env python3
"""Extract named scrolls from before.phext by coordinate."""
import re, sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
scrolls = parse("/home/hatch/workspace/thirst-quest/p072/before.phext")
want = sys.argv[1:]
for coord, text in scrolls:
    if coord in want:
        print(f"===== {coord} =====")
        print(text)
        print()
