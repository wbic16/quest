#!/usr/bin/env python3
"""Paper 113 detection-list update (1.1.6), applied AFTER scoring, mirroring
integrate_p116.py's detection/skim edits."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P116 = Path.home()/"workspace"/"thirst-quest"/"p116"
P117 = Path.home()/"workspace"/"thirst-quest"/"p117"
BUILDER = RT/"build_research_phext.py"
src = BUILDER.read_text(encoding="utf-8")
T = P117/"texts"; T116 = P116/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def rep(s, old, new):
    n = s.count(old); assert n==1, f"anchor {n}x: {old[:70]!r}"; return s.replace(old, new, 1)
_det111 = text("edit_detection111.txt", T116).rstrip()
src = rep(src, _det111, _det111 + " " + text("edit_detection113.txt").rstrip())
_skim111 = text("edit_skim111.txt", T116).rstrip()
src = rep(src, _skim111, _skim111 + "\n" + text("edit_skim113.txt").rstrip())
BUILDER.write_text(src, encoding="utf-8")
print("detection updated; builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
