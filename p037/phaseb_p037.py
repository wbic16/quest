#!/usr/bin/env python3
"""Paper 037 phase B: drawing prepend at 1.4.1."""
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p037/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
a = """The counts at the drawing of Paper 036
(2026-11-24): the phext stands at 1,299"""
assert src.count(a) == 1, src.count(a)
src = src.replace(a, body("edit_drawing37.txt") + "\n\n" + a, 1)
print("drawing prepended")
open(BUILDER, "w", encoding="utf-8").write(src)
print("phase B applied")
