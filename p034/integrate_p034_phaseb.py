#!/usr/bin/env python3
"""Paper 034 phase B: prepend the Paper 034 drawing to scroll 1.4.1."""
import sys

BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p034/texts/"

def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()

src = open(BUILDER, encoding="utf-8").read()
a = """The counts at the drawing of Paper 033
(2026-11-21):"""
assert src.count(a) == 1, src.count(a)
src = src.replace(a, body("edit_drawing34.txt") + "\n\n" + a, 1)
open(BUILDER, "w", encoding="utf-8").write(src)
print("drawing prepended")
