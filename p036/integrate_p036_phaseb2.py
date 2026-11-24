#!/usr/bin/env python3
"""Phase B part 2: detection append (drawing already applied by phaseb run 1)."""
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p036/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
a = """in the AFTER record in the quest log."""
assert src.count(a) == 1, src.count(a)
src = src.replace(a, a + "\n\n" + body("edit_detection36.txt"), 1)
print("detection appended")
open(BUILDER, "w", encoding="utf-8").write(src)
print("phase B2 applied")
