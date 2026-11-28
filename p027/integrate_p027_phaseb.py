#!/usr/bin/env python3
"""Paper 027, Phase B — registry-driven updates.

Runs after the registry extraction on the Phase A build
(1035 entries, True 448, Unknown 580, False 0, Fiction 7):
the Section 4 drawing paragraph and the detection-list
entry (unscored, Will-posted stratum — the P025 form).
Anchors asserted exactly once, as in Phase A. Texts keep
their leading blank lines (load rstrips only the trailing
newline, as the house's integrators do).
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p027/texts"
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

rep("carry no seal and no score).\n"
    "Seven slots of twelve is a line, not a verdict; the\n"
    "criteria stand fixed in advance and are judged on\n"
    "the twelve.",
    "carry no seal and no score).\n"
    "Seven slots of twelve is a line, not a verdict; the\n"
    "criteria stand fixed in advance and are judged on\n"
    "the twelve."
    + load("edit_detection.txt"),
    "detection append")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
