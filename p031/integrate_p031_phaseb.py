#!/usr/bin/env python3
"""Paper 031 phase B: prepend the drawing paragraph in 1.4.1 (counts read off
the completed registry extraction), ahead of the Study S016 drawing."""
import pathlib, sys

TRACKER = pathlib.Path.home() / "workspace/research-tracker"
WORK = pathlib.Path.home() / "workspace/thirst-quest/p031/texts"
BUILDER = TRACKER / "build_research_phext.py"

src = BUILDER.read_text(encoding="utf-8")
drawing = (WORK / "edit_drawing31.txt").read_text(encoding="utf-8").strip()
anchor = "The counts at the drawing of Study S016\n(2026-11-20):"
n = src.count(anchor)
if n != 1:
    print(f"anchor count {n} != 1 — aborting, nothing written")
    sys.exit(1)
src = src.replace(anchor, drawing + "\n\n" + anchor)
BUILDER.write_text(src, encoding="utf-8")
print("phase B applied: drawing paragraph prepended in 1.4.1")
