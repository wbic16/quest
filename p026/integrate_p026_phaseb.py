#!/usr/bin/env python3
"""Paper 026, Phase B — registry- and score-driven updates.

Runs after score_p026.py: the Section 4 drawing paragraph (counts
from the extracted registry: 1009 entries, True 442, Unknown 560,
False 0, Fiction 7) and the detection-list figures (from
score_p026_output.json). Anchors asserted exactly once, as in
Phase A. Texts keep their leading blank lines (load rstrips only
the trailing newline, as the house's integrators do).
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p026/texts"
src = B.read_text(encoding="utf-8")
ORIG_LEN = len(src)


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


rep("and the rule of thumb, as their source states them.",
    "and the rule of thumb, as their source states them."
    + load("edit_drawing.txt"),
    "drawing append")

rep("carry no seal and no score). Six papers of twelve is a\n"
    "line, not a verdict; the criteria stand fixed in\n"
    "advance and are judged on the twelve.",
    "carry no seal and no score). Six papers of twelve is a\n"
    "line, not a verdict; the criteria stand fixed in\n"
    "advance and are judged on the twelve."
    + load("edit_detection.txt"),
    "detection append")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
