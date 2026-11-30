#!/usr/bin/env python3
"""TLUF claim filing of 2026-11-29 — integration into
build_research_phext.py. Two concepts (1.2.1213, 1.2.1214), both
Unknown/attributed, filed without a chapter or paper number under
Will's ruling (TLUF + 2 unknowns). Mirrors integrate_p114.py's
anchor discipline: every anchor counted exactly once before
replacement; entering builder sha re-verified at run time."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P114 = Path.home()/"workspace"/"thirst-quest"/"p114"
P115 = Path.home()/"workspace"/"thirst-quest"/"p115"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "484a11807154a4eea1015a25e91a049344b5ec32f00c8611612f85e4754e9121"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P115/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

# 1. The two concept scrolls, before the Foundations section marker.
CONCEPTS = [(n, text(f"c{n}.txt").rstrip()) for n in (1213, 1214)]
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)

# 2. Concept map: header count + the unclustered appendix at the
#    map scroll's tail (end of the Cluster BC entry).
src = rep(src, "CLUSTERS (1212 canonical concepts after Paper 109)",
          "CLUSTERS (1214 canonical concepts after the claim filing of 2026-11-29)")
bc_tail = "Cluster J weighed in full\nat the founding and not joined;\n1.2.716 remains J's only\nresident)."
src = rep(src, bc_tail, bc_tail + text("edit_map_appendix.txt").rstrip())

# 3. Statements tally (1.5.3): the Paper 109 block replaced whole.
old_tally = text("edit_tally109.txt", P114/"texts").rstrip()
src = rep(src, old_tally, text("edit_tally115.txt").rstrip())

# 4. The path (1.5.5): the filing's entry, then the NEXT block
#    refreshed (its Pass #56 line was stale — Pass #56 has run;
#    Pass #57 stands due at Paper 130 or 1,240 concepts).
next_old = ("NEXT: the next restructuring pass\n(Pass #56) stands due — the\n"
            "1,200-concept line was crossed at\nPaper 107 (the Paper 130 line\n"
            "stands); the next paper is Paper\n110; questions stand open at Q491.")
src = rep(src, next_old, text("edit_path115.txt").rstrip())

BUILDER.write_text(src, encoding="utf-8")
print("integrated claim filing: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
