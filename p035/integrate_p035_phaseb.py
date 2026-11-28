#!/usr/bin/env python3
"""Paper 035 phase B: prepend the Paper 035 drawing to scroll 1.4.1,
and append the Paper 035 entry to the detection list (1.1.6) after the
Paper 030 entry. The detection entry carries the seal and the filed
actuals; its score figures are entered separately in the scoring pass,
so no score line stands in it. Mirrors integrate_p034_phaseb.py and
the detection half of integrate_p030_phaseb.py."""
import sys

BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p035/texts/"

def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()

src = open(BUILDER, encoding="utf-8").read()

a = """The counts at the drawing of Paper 034
(2026-11-21):"""
assert src.count(a) == 1, src.count(a)
src = src.replace(a, body("edit_drawing35.txt") + "\n\n" + a, 1)
print("drawing prepended")

a2 = """Ten papers of
twelve is a line, not a verdict; the criteria
stand fixed in advance and are judged on the
twelve."""
assert src.count(a2) == 1, src.count(a2)
src = src.replace(a2, a2 + "\n\n" + body("edit_detection35.txt"), 1)
print("detection appended")

open(BUILDER, "w", encoding="utf-8").write(src)
print("phase B applied")
