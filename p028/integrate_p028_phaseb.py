#!/usr/bin/env python3
"""Paper 028, Phase B — registry-driven updates.

Runs after the registry extraction on the Phase A build
(1061 entries, True 453, Unknown 601, False 0, Fiction 7):
the Section 4 drawing paragraph and the detection-list
entry (scored sample paper — filed actuals recorded,
score computed by script in the same pass and entered
in the quest log). Anchors asserted exactly once.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p028/texts"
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

rep("the eight slots taken (020, 021, 023, 024, 026;\n"
    "slots 3, 6 and 8, Papers 022, 025 and 027, carry no\n"
    "seal and no score). Eight papers of twelve is a\n"
    "line, not a verdict; the criteria stand fixed in\n"
    "advance and are judged on the twelve.",
    "the eight slots taken (020, 021, 023, 024, 026;\n"
    "slots 3, 6 and 8, Papers 022, 025 and 027, carry no\n"
    "seal and no score). Eight papers of twelve is a\n"
    "line, not a verdict; the criteria stand fixed in\n"
    "advance and are judged on the twelve."
    + load("edit_detection.txt"),
    "detection append")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
