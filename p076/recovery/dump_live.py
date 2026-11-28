import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
live = dict(parse("/home/hatch/workspace/research-tracker/research.phext"))
import os
out = "/home/hatch/workspace/thirst-quest/p076/recovery/live"
os.makedirs(out, exist_ok=True)
targets = ["1.1.1/1.1.1/1.2.523"] + [f"1.1.1/1.1.1/1.2.{n}" for n in range(896,902)] + \
          [f"1.1.1/1.1.1/94.{s}.{t}" for s,t in [(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(2,1),(2,2),(3,1)]]
for t in targets:
    name = t.split("/")[-1].replace(".", "_") + ".txt"
    open(os.path.join(out, name), "w").write(live[t])
    print(name, len(live[t]))
