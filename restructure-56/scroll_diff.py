#!/usr/bin/env python3
"""Pass #56 scroll diff: parse before/after with the house parser and
report exactly which coordinates changed."""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/workspace/phext"))
from parse_phext import parse  # noqa: E402

D = os.path.expanduser("~/workspace/thirst-quest/restructure-56")

before = dict(parse(os.path.join(D, "before.phext")))
after = dict(parse(os.path.join(D, "after.phext")))
print(f"scrolls: before {len(before)}, after {len(after)}")
bk, ak = set(before), set(after)
print(f"coords only in before: {sorted(bk - ak)}")
print(f"coords only in after: {sorted(ak - bk)}")
changed = sorted(c for c in bk & ak if before[c] != after[c])
print(f"changed coordinates ({len(changed)}): {changed}")
