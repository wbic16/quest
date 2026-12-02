#!/usr/bin/env python3
"""Paper 116 skim update (1.1.6), applied AFTER scoring, mirroring integrate_detection114.py.
(The detection entry proper was appended with the ledger entry in integrate_p119.py,
the two scrolls carrying the same entry text, as at Paper 114.)"""
import hashlib
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P118 = Path.home()/"workspace"/"thirst-quest"/"p118"
P119 = Path.home()/"workspace"/"thirst-quest"/"p119"
BUILDER = RT/"build_research_phext.py"
src = BUILDER.read_text(encoding="utf-8")
def text(name, base): return (base/name).read_text(encoding="utf-8")
def rep(s, old, new):
    n = s.count(old); assert n==1, f"anchor {n}x: {old[:70]!r}"; return s.replace(old, new, 1)
_skim114 = text("edit_skim114.txt", P118/"texts").rstrip()
src = rep(src, _skim114, _skim114 + "\n" + text("edit_skim116.txt", P119/"texts").rstrip())
BUILDER.write_text(src, encoding="utf-8")
print("skim updated; builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
