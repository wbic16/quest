#!/usr/bin/env python3
"""Phase B: prepend the Paper 029 drawing paragraph in scroll 1.4.1
(newest drawing first), ahead of the Paper 028 drawing."""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p029/texts"
src = B.read_text(encoding="utf-8")

drawing = (T / "edit_drawing29.txt").read_text(encoding="utf-8").rstrip("\n")
anchor = "The counts at the drawing of Paper 028\n(2026-11-19)"
n = src.count(anchor)
if n != 1:
    print(f"FAIL: anchor occurs {n} times")
    sys.exit(1)
src = src.replace(anchor, drawing + "\n\n" + anchor, 1)
B.write_text(src, encoding="utf-8")
print("phase B applied")
