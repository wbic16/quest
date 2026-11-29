#!/usr/bin/env python3
"""Paper 109 integration into build_research_phext.py. Mirrors integrate_p113.py.
Entering builder sha256 must equal EXPECTED_SHA (re-verified at run time)."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P113 = Path.home()/"workspace"/"thirst-quest"/"p113"
P114 = Path.home()/"workspace"/"thirst-quest"/"p114"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "29bd144be6c0ad8d18012fb00f01fc2fcecff937c64a7cd06c393a0a11110cba"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P114/"texts"; T113 = P113/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[]
for kind,sec,fname in [("chapter","1.1","ch126_11.txt"),("scroll","1.2","ch126_12.txt"),("scroll","1.3","ch126_13.txt"),("scroll","1.4","ch126_14.txt"),("scroll","1.5","ch126_15.txt"),("scroll","1.6","ch126_16.txt"),("section","2.1","ch126_21.txt"),("scroll","2.2","ch126_22.txt"),("section","3.1","ch126_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1202,1213)]

src = rep(src, "# World-model narrative — v121 (after Paper 107, 2026-11-28)", "# World-model narrative — v122 (after Paper 109, 2026-11-29)")
_narr107 = text("edit_narrative107.txt", T113).rstrip()
src = rep(src, _narr107, _narr107 + "\n\n" + text("edit_narrative109.txt").rstrip())
_src107 = text("edit_srcindex107.txt", T113).rstrip().lstrip("\n")
src = rep(src, _src107, _src107 + text("edit_srcindex109.txt").rstrip().lstrip("\n"))
_led107 = text("edit_ledger107.txt", T113).rstrip()
src = rep(src, _led107, _led107 + "\n" + text("edit_ledger109.txt").rstrip())
src = rep(src, "CLUSTERS (1201 canonical concepts after Paper 107)", "CLUSTERS (1212 canonical concepts after Paper 109)")
src = rep(src, "itself: under decay in index\ndistance, it costs nothing in m.\n\nCluster P — reasoning", "itself: under decay in index\ndistance, it costs nothing in m.\n\n" + text("edit_clusterO109.txt").rstrip() + "\n\nCluster P — reasoning")
src = rep(src, "Paper 107's machines (Chapter\n125):", text("edit_machines109.txt").rstrip() + "\n\nPaper 107's machines (Chapter\n125):")
old_tally = text("edit_tally107.txt", T113).rstrip(); new_tally = text("edit_tally109.txt").rstrip()
src = rep(src, old_tally, new_tally)
src = rep(src, "held-text entry stands annotated with the\ncensus.", "held-text entry stands annotated with the\ncensus.\n" + text("edit_ref109.txt").rstrip())
src = rep(src, "and so on to 125.3.1 — 124 of them", "and so on to 126.3.1 — 125 of them")
src = rep(src, "The standoff companions run to\n125.3.1 — 124 of them", "The standoff companions run to\n126.3.1 — 125 of them")
next_old = "NEXT: the next restructuring pass\n(Pass #57) stands due at Paper 130\nor 1,240 canonical concepts,\nwhichever comes first (the Paper\n130 line stands); the next paper\nis Paper 108; questions stand open\nat Q488."
src = rep(src, next_old, text("edit_path109.txt").rstrip())
_res107 = text("edit_researchers107.txt", T113).rstrip()
src = rep(src, _res107, _res107 + text("edit_researchers109.txt").rstrip())
src = rep(src, "THE COUNT: 514 named researchers, six companies and two machine authors — 485\nacross the 107 papers and Fringe F001; 38 named for the studies", "THE COUNT: 516 named researchers, six companies and two machine authors — 487\nacross the 109 papers and Fringe F001; 38 named for the studies")
src = rep(src, "115 checks stand run", "116 checks stand run")
src = rep(src, "105, 106 and 107, Studies S004,", "105, 106, 107 and 109, Studies S004,")
_det107 = text("edit_detection107.txt", T113).rstrip()
src = rep(src, _det107, _det107 + " " + text("edit_detection109.txt").rstrip())
_skim107 = text("edit_skim107.txt", T113).rstrip()
src = rep(src, _skim107, _skim107 + "\n" + text("edit_skim109.txt").rstrip())
_draw107 = text("edit_drawing107.txt", T113).rstrip()
src = rep(src, _draw107, text("edit_drawing109.txt").rstrip() + "\n" + _draw107)
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
tail_anchor = '    ("section", """# 125.3.1 — References: the FDR literature'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('""")', start) + len('""")')
tuples = "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + "," + tuples + src[close:]
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 109: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
