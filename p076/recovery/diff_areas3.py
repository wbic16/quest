import sys, difflib
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
before = dict(parse("/home/hatch/workspace/thirst-quest/p076/before.phext"))
live = dict(parse("/home/hatch/workspace/research-tracker/research.phext"))
for k in ["1.1.1/1.1.1/1.1.2","1.1.1/1.1.1/1.1.4","1.1.1/1.1.1/1.1.5","1.1.1/1.1.1/1.1.6","1.1.1/1.1.1/1.4.1"]:
    d = list(difflib.unified_diff(before[k].splitlines(), live[k].splitlines(), lineterm="", n=0))
    adds = [l for l in d if l.startswith("+") and not l.startswith("+++")]
    dels = [l for l in d if l.startswith("-") and not l.startswith("---")]
    print(f"===== {k}: +{len(adds)} -{len(dels)} lines =====")
    for l in dels: print(l)
    for l in adds: print(l)
