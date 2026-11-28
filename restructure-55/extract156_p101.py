import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
scrolls = dict(parse("/home/hatch/workspace/thirst-quest/restructure-52/before.phext"))
for full, text in scrolls.items():
    if full.split("/")[2] == "1.5.6":
        open("census_156_p101.txt", "w").write(text)
        print("chars:", len(text))
