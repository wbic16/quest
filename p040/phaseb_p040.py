#!/usr/bin/env python3
"""Phase B for Paper 040: prepend the registry drawing paragraph
at 1.4.1, anchored on Paper 039's drawing opening lines. The
extractor's counts were verified against the drawing text before
this ran (1,397 / True 542 = 440 stipulation + 102 verified /
Unknown 846 / False 2 / Fiction 7)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p040/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
anchor = """The counts at the drawing of Paper 039
(2026-11-24): the phext stands at 1,372"""
n = src.count(anchor)
if n != 1:
    print(f"FAIL phase B anchor: {n}"); sys.exit(1)
src = src.replace(anchor, body("edit_drawing40.txt") + "\n\n" + anchor, 1)
open(BUILDER, "w", encoding="utf-8").write(src)
print("ok phase B drawing prepend")
