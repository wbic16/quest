#!/usr/bin/env python3
"""Paper 114 integration into build_research_phext.py. Mirrors integrate_p117.py.
Entering builder sha256 must equal EXPECTED_SHA (re-verified at run time)."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P117 = Path.home()/"workspace"/"thirst-quest"/"p117"
P118 = Path.home()/"workspace"/"thirst-quest"/"p118"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "a65bdbc56490e5b5b8a6a1d692d69be2f0c771e56126a7eb759c3b2c0d6b2cb7"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P118/"texts"; T117 = P117/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[]
for kind,sec,fname in [("chapter","1.1","ch130_11.txt"),("scroll","1.2","ch130_12.txt"),("scroll","1.3","ch130_13.txt"),("scroll","1.4","ch130_14.txt"),("scroll","1.5","ch130_15.txt"),("scroll","1.6","ch130_16.txt"),("section","2.1","ch130_21.txt"),("scroll","2.2","ch130_22.txt"),("section","3.1","ch130_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1247,1261)]

src = rep(src, "# World-model narrative — v124 (after Paper 113, 2026-12-01)", "# World-model narrative — v125 (after Paper 114, 2026-12-01)")
_narr113 = text("edit_narrative113.txt", T117).rstrip()
src = rep(src, _narr113, _narr113 + "\n\n" + text("edit_narrative114.txt").rstrip())
_src113 = text("edit_srcindex113.txt", T117).rstrip().lstrip("\n")
src = rep(src, _src113, _src113 + text("edit_srcindex114.txt").rstrip().lstrip("\n"))
_led113 = text("edit_ledger113.txt", T117).rstrip()
assert src.count(_led113)==2, f"ledger113 anchor {src.count(_led113)}x"
src = src.replace(_led113, _led113 + "\n" + text("edit_ledger114.txt").rstrip())
src = rep(src, "CLUSTERS (1246 canonical concepts after Paper 113)", "CLUSTERS (1260 canonical concepts after Paper 114)")
src = rep(src, "and founds no new\nfoundation.\n\nCLUSTER AW", "and founds no new\nfoundation.\n\n" + text("edit_clusterAT114.txt").rstrip() + "\n\nCLUSTER AW")
src = rep(src, "Paper 113's machines (Chapter 129):", text("edit_machines114.txt").rstrip() + "\n\nPaper 113's machines (Chapter 129):")
old_tally = text("edit_tally113.txt", T117).rstrip(); new_tally = text("edit_tally114.txt").rstrip()
src = rep(src, old_tally, new_tally)
src = rep(src, "the would-be pool now stands at 1,252.", "the would-be pool now stands at 1,252." + text("edit_ref114.txt").rstrip())
src = rep(src, "and so on to 129.3.1 — 127 of them", "and so on to 130.3.1 — 128 of them")
_path113 = text("edit_path113.txt", T117).rstrip()
src = rep(src, _path113, text("edit_path114.txt").rstrip())
_res113 = text("edit_researchers113.txt", T117).rstrip()
src = rep(src, _res113, _res113 + text("edit_researchers114.txt").rstrip())
src = rep(src, "THE COUNT: 519 named researchers, six companies and two machine authors — 490", "THE COUNT: 521 named researchers, six companies and two machine authors — 492")
src = rep(src, "118 checks stand run", "119 checks stand run")
src = rep(src, "105, 106, 107, 109, 111 and 113, Studies S004,", "105, 106, 107, 109, 111, 113 and 114, Studies S004,")
_draw113 = text("edit_drawing113.txt", T117).rstrip()
src = rep(src, _draw113, text("edit_drawing114.txt").rstrip() + "\n" + _draw113)
_wei_line = "NOVELTY SCORE (first drawing 2026-12-01; last updated 2026-12-01): True 2, False 0, Unknown 23, Fiction 0. — Zijian Wei"
src = rep(src, _wei_line, _wei_line + "\n" + text("edit_researchers114b.txt").rstrip())
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
tail_anchor = '    ("section", """# 129.3.1 — References: the multiple-testing'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('""")', start) + len('""")')
tuples = "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + "," + tuples + src[close+1:]
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 114: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
