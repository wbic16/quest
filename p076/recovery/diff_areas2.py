import sys, difflib
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
before = dict(parse("/home/hatch/workspace/thirst-quest/p076/before.phext"))
live = dict(parse("/home/hatch/workspace/research-tracker/research.phext"))
for k in ["1.1.1/1.1.1/1.5.2","1.1.1/1.1.1/1.5.6"]:
    d = list(difflib.unified_diff(before[k].splitlines(), live[k].splitlines(), lineterm="", n=1))
    print(f"===== {k} =====")
    print("\n".join(d))
