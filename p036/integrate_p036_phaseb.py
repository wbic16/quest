#!/usr/bin/env python3
"""Paper 036 phase B: drawing prepend at 1.4.1 + detection append at 1.1.6."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p036/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
a = """The counts at the drawing of Paper 035
(2026-11-23):"""
assert src.count(a) == 1, src.count(a)
src = src.replace(a, body("edit_drawing36.txt") + "\n\n" + a, 1)
print("drawing prepended")
# detection anchor: tail of edit_detection35 body
import pathlib
det35 = pathlib.Path("/home/hatch/workspace/thirst-quest/p035/texts/edit_detection35.txt").read_text().strip("\n").strip()
assert src.count(det35) == 1, src.count(det35)
src = src.replace(det35, det35 + "\n\n" + body("edit_detection36.txt"), 1)
print("detection appended")
open(BUILDER, "w", encoding="utf-8").write(src)
print("phase B applied")
