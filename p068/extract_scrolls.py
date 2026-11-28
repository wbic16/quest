import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
scrolls = parse("/home/hatch/workspace/thirst-quest/p068/before.phext")
want = sys.argv[1:]
for coord, text in scrolls:
    c = "/".join(str(x) for x in coord) if isinstance(coord, tuple) else str(coord)
    if any(c.endswith(w) or w in c for w in want):
        print(f"===== {c} =====")
        print(text)
