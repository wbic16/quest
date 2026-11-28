#!/usr/bin/env python3
"""Paper 032 Phase B: prepend the registry drawing to 1.4.1 in the builder.
Mirrors integrate_p031_phaseb.py."""
import pathlib

TRACKER = pathlib.Path.home() / "workspace/research-tracker"
WORK = pathlib.Path.home() / "workspace/thirst-quest/p032/texts"
BUILDER = TRACKER / "build_research_phext.py"

src = BUILDER.read_text(encoding="utf-8")
drawing = (WORK / "edit_drawing32.txt").read_text(encoding="utf-8").strip()
anchor = "The counts at the drawing of Study S016\n(2026-11-20):"
assert src.count(anchor) == 1, src.count(anchor)
src = src.replace(anchor, drawing + "\n\n" + anchor, 1)
BUILDER.write_text(src, encoding="utf-8")
print("phase B applied")
