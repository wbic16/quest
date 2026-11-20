#!/usr/bin/env python3
"""Phase B: prepend the Paper 030 drawing paragraph in scroll 1.4.1
(newest drawing first), ahead of the Paper 029 drawing, and append
the Paper 030 entry to the detection list (1.1.6) after the Paper 028
entry. The detection entry carries the seal and the filed actuals;
its score figures are entered separately in the scoring pass, so no
score line stands in it. Mirrors integrate_p029_phaseb.py and the
detection half of integrate_p028_phaseb.py."""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p030/texts"
src = B.read_text(encoding="utf-8")


def load(name):
    return (T / name).read_text(encoding="utf-8").rstrip("\n")


def rep(old, new, label):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {label}: anchor occurs {n} times")
        sys.exit(1)
    src = src.replace(old, new, 1)
    print(f"ok {label}")


drawing = load("edit_drawing30.txt")
rep("The counts at the drawing of Paper 029\n(2026-11-19,",
    drawing + "\n\n" + "The counts at the drawing of Paper 029\n(2026-11-19,",
    "drawing prepend")

rep("Nine papers of twelve is a line, not a verdict;\n"
    "the criteria stand fixed in advance and are\n"
    "judged on the twelve.",
    "Nine papers of twelve is a line, not a verdict;\n"
    "the criteria stand fixed in advance and are\n"
    "judged on the twelve."
    + load("edit_detection.txt"),
    "detection append")

B.write_text(src, encoding="utf-8")
print("phase B applied")
