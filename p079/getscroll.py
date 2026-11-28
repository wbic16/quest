import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
sys.path.insert(0, "/home/hatch/workspace/research-tracker/phextura")
from parse_phext import parse
import convert as C
d = {C.coord_tuple(c): t for c, t in parse("/home/hatch/workspace/thirst-quest/p079/before.phext")}
if sys.argv[1] == "grep":
    term = sys.argv[2]
    for c, t in sorted(d.items()):
        if term.lower() in t.lower():
            print(C.coord_str(c), "|", t.strip().split("\n")[0][:100])
else:
    for a in sys.argv[1:]:
        t = d.get(tuple(int(x) for x in a.split(".")))
        print("=====", a)
        print(t if t is not None else "MISSING")
