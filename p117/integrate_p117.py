#!/usr/bin/env python3
"""Paper 113 integration into build_research_phext.py. Mirrors integrate_p116.py.
Entering builder sha256 must equal EXPECTED_SHA (re-verified at run time)."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P114 = Path.home()/"workspace"/"thirst-quest"/"p114"
P115 = Path.home()/"workspace"/"thirst-quest"/"p115"
P116 = Path.home()/"workspace"/"thirst-quest"/"p116"
P117 = Path.home()/"workspace"/"thirst-quest"/"p117"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "0a67f47d126df26f2a4a9b3f19859e105389027e3d78651f2896ddc6749af09a"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P117/"texts"; T114 = P114/"texts"; T116 = P116/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[]
for kind,sec,fname in [("chapter","1.1","ch129_11.txt"),("scroll","1.2","ch129_12.txt"),("scroll","1.3","ch129_13.txt"),("scroll","1.4","ch129_14.txt"),("scroll","1.5","ch129_15.txt"),("scroll","1.6","ch129_16.txt"),("section","2.1","ch129_21.txt"),("scroll","2.2","ch129_22.txt"),("section","3.1","ch129_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1232,1247)]

src = rep(src, "# World-model narrative — v123 (after Paper 111, 2026-11-30)", "# World-model narrative — v124 (after Paper 113, 2026-12-01)")
_narr111 = text("edit_narrative111.txt", T116).rstrip()
src = rep(src, _narr111, _narr111 + "\n\n" + text("edit_narrative113.txt").rstrip())
_src111 = text("edit_srcindex111.txt", T116).rstrip().lstrip("\n")
src = rep(src, _src111, _src111 + text("edit_srcindex113.txt").rstrip().lstrip("\n"))
_led111 = text("edit_ledger111.txt", T116).rstrip()
src = rep(src, _led111, _led111 + "\n" + text("edit_ledger113.txt").rstrip())
src = rep(src, "CLUSTERS (1231 canonical concepts after Paper 111)", "CLUSTERS (1246 canonical concepts after Paper 113)")
_cl111 = text("edit_clusterO111.txt", T116).rstrip()
src = rep(src, _cl111, _cl111 + "\n\n" + text("edit_clusterO113.txt").rstrip())
src = rep(src, "Paper 111's machines (Chapter 127):", text("edit_machines113.txt").rstrip() + "\n\nPaper 111's machines (Chapter 127):")
old_tally = text("edit_tally111.txt", T116).rstrip(); new_tally = text("edit_tally113.txt").rstrip()
src = rep(src, old_tally, new_tally)
src = rep(src, "the would-be pool now stands at 1,237.", "the would-be pool now stands at 1,237." + text("edit_ref113.txt").rstrip())
src = rep(src, "and so on to 127.3.1 — 126 of them", "and so on to 129.3.1 — 127 of them")
_path111 = text("edit_path111.txt", T116).rstrip()
src = rep(src, _path111, text("edit_path113.txt").rstrip())
_res111 = text("edit_researchers111.txt", T116).rstrip()
src = rep(src, _res111, _res111 + text("edit_researchers113.txt").rstrip())
src = rep(src, "THE COUNT: 518 named researchers, six companies and two machine authors — 489", "THE COUNT: 519 named researchers, six companies and two machine authors — 490")
src = rep(src, "117 checks stand run", "118 checks stand run")
src = rep(src, "105, 106, 107, 109 and 111, Studies S004,", "105, 106, 107, 109, 111 and 113, Studies S004,")
_draw111 = text("edit_drawing111.txt", T116).rstrip()
src = rep(src, _draw111, text("edit_drawing113.txt").rstrip() + "\n" + _draw111)
# researchers entry: append Wei's entry after Hiep's novelty score line
_hiep_line = "NOVELTY SCORE (first drawing 2026-11-30; last updated 2026-11-30): True 2, False 0, Unknown 26, Fiction 0. — Dao Quang Hiep"
src = rep(src, _hiep_line, _hiep_line + "\n" + text("edit_researchers113b.txt").rstrip())
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
tail_anchor = '    ("section", """# 127.3.1 — References: the mixture-learning and optimal-recovery literature; frontier census run entire'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('""")', start) + len('""")')
RES = text("ch128_reservation.txt").rstrip()
tuples = f'\n    ("chapter", """{RES}"""),' + "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + "," + tuples + src[close+1:]  # src[close] is the original separator comma; the last inserted tuple carries its own
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 113: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
