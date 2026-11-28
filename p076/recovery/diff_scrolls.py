import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

before = dict(parse("/home/hatch/workspace/thirst-quest/p076/before.phext"))
live = dict(parse("/home/hatch/workspace/research-tracker/research.phext"))
print("before scrolls:", len(before), " live scrolls:", len(live))
allk = sorted(set(before) | set(live), key=lambda c: [int(x) for grp in c.split("/") for x in grp.split(".")])
for k in allk:
    b, l = before.get(k), live.get(k)
    if b is None:
        print(f"ADDED    {k}  ({len(l)} chars)  {l.strip().splitlines()[0][:90] if l.strip() else '(empty)'}")
    elif l is None:
        print(f"REMOVED  {k}")
    elif b != l:
        print(f"CHANGED  {k}  ({len(b)} -> {len(l)} chars)")
