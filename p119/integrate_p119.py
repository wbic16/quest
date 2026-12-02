#!/usr/bin/env python3
"""Paper 116 integration into build_research_phext.py. Mirrors integrate_p118.py.
Entering builder sha256 must equal EXPECTED_SHA (re-verified at run time)."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P118 = Path.home()/"workspace"/"thirst-quest"/"p118"
P119 = Path.home()/"workspace"/"thirst-quest"/"p119"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "86c045bd07bc180e84b9c6b9ad78ef4b028c67b7679ca5f8f3732a495b14973b"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P119/"texts"; T118 = P118/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[("chapter","1.1",text("ch131_11.txt").rstrip())]
for kind,sec,fname in [("chapter","1.1","ch132_11.txt"),("scroll","1.2","ch132_12.txt"),("scroll","1.3","ch132_13.txt"),("scroll","1.4","ch132_14.txt"),("scroll","1.5","ch132_15.txt"),("scroll","1.6","ch132_16.txt"),("section","2.1","ch132_21.txt"),("scroll","2.2","ch132_22.txt"),("section","3.1","ch132_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1261,1275)]

src = rep(src, "# World-model narrative — v125 (after Paper 114, 2026-12-01)", "# World-model narrative — v126 (after Paper 116, 2026-12-02)")
_narr114 = text("edit_narrative114.txt", T118).rstrip()
src = rep(src, _narr114, _narr114 + "\n\n" + text("edit_narrative116.txt").rstrip())
_src114 = text("edit_srcindex114.txt", T118).rstrip().lstrip("\n")
src = rep(src, _src114, _src114 + text("edit_srcindex116.txt").rstrip().lstrip("\n"))
_led114 = text("edit_ledger114.txt", T118).rstrip()
assert src.count(_led114)==2, f"ledger114 anchor {src.count(_led114)}x"
src = src.replace(_led114, _led114 + "\n" + text("edit_ledger116.txt").rstrip())
src = rep(src, "CLUSTERS (1260 canonical concepts after Paper 114)", "CLUSTERS (1274 canonical concepts after Paper 116)")
src = rep(src, "instrument, both times.\nF. Proof", "instrument, both times.\n" + text("edit_clusterE116.txt").rstrip() + "\nF. Proof")
src = rep(src, "Paper 114's machines (Chapter 130):", text("edit_machines116.txt").rstrip() + "\n\nPaper 114's machines (Chapter 130):")
old_tally = text("edit_tally114.txt", T118).rstrip(); new_tally = text("edit_tally116.txt").rstrip()
src = rep(src, old_tally, new_tally)
src = rep(src, "the would-be pool now stands at 1,287.", "the would-be pool now stands at 1,287." + text("edit_ref116.txt").rstrip())
src = rep(src, "and so on to 130.3.1 — 128 of them", "and so on to 132.3.1 — 129 of them")
_path114 = text("edit_path114.txt", T118).rstrip()
src = rep(src, _path114, text("edit_path116.txt").rstrip())
_res114 = text("edit_researchers114.txt", T118).rstrip()
src = rep(src, _res114, _res114 + text("edit_researchers116.txt").rstrip())
src = rep(src, "THE COUNT: 521 named researchers, six companies and two machine authors — 492", "THE COUNT: 522 named researchers, six companies and two machine authors — 493")
src = rep(src, "119 checks stand run", "120 checks stand run")
src = rep(src, "105, 106, 107, 109, 111, 113 and 114, Studies S004,", "105, 106, 107, 109, 111, 113, 114 and 116, Studies S004,")
_draw114 = text("edit_drawing114.txt", T118).rstrip()
src = rep(src, _draw114, text("edit_drawing116.txt").rstrip() + "\n" + _draw114)
_du_line = "NOVELTY SCORE (first drawing 2026-12-01;\nlast updated 2026-12-01): True 2, False\n0, Unknown 22, Fiction 0. — Wenyu Du"
src = rep(src, _du_line, _du_line + "\n" + text("edit_researchers116b.txt").rstrip())
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
tail_anchor = '    ("section", """# 130.3.1 — References (36) and the frontier'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('""")', start) + len('""")')
tuples = "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + "," + tuples + src[close+1:]
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 116: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
