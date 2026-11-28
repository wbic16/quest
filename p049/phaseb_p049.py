#!/usr/bin/env python3
"""Phase B for Paper 049: prepend the registry drawing paragraph
at 1.4.1, anchored on Paper 048's drawing opening lines. The
extractor's counts were verified against the drawing text before
this ran (1,592 / True 566 = 446 stipulation + 120 verified /
Unknown 1,017 / False 2 / Fiction 7)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p049/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
anchor = """The counts at the drawing of Paper 048
(2026-11-24): the phext stands at 1,570"""
n = src.count(anchor)
if n != 1:
    print(f"FAIL phase B anchor: {n}"); sys.exit(1)
src = src.replace(anchor, body("edit_drawing49.txt") + "\n\n" + anchor, 1)
open(BUILDER, "w", encoding="utf-8").write(src)
print("ok phase B drawing prepend")
