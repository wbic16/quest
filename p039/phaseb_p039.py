#!/usr/bin/env python3
"""Phase B: prepend the Paper 039 drawing paragraph at 1.4.1."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p039/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
anchor = """The counts at the drawing of Paper 038
(2026-11-24): the phext stands at 1,352"""
n = src.count(anchor)
if n != 1:
    print(f"FAIL anchor: {n}"); sys.exit(1)
src = src.replace(anchor, body("edit_drawing39.txt") + "\n\n" + anchor, 1)
open(BUILDER, "w", encoding="utf-8").write(src)
print("drawing prepended")
