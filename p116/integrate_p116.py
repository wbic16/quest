#!/usr/bin/env python3
"""Paper 111 integration into build_research_phext.py. Mirrors integrate_p114.py.
Entering builder sha256 must equal EXPECTED_SHA (re-verified at run time)."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P114 = Path.home()/"workspace"/"thirst-quest"/"p114"
P115 = Path.home()/"workspace"/"thirst-quest"/"p115"
P116 = Path.home()/"workspace"/"thirst-quest"/"p116"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "ca6aef273087cdacecf066781f121c945d0192f9ce51c754ff06fa1ebf4cd3b7"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P116/"texts"; T114 = P114/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[]
for kind,sec,fname in [("chapter","1.1","ch127_11.txt"),("scroll","1.2","ch127_12.txt"),("scroll","1.3","ch127_13.txt"),("scroll","1.4","ch127_14.txt"),("scroll","1.5","ch127_15.txt"),("scroll","1.6","ch127_16.txt"),("section","2.1","ch127_21.txt"),("scroll","2.2","ch127_22.txt"),("section","3.1","ch127_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1215,1232)]

src = rep(src, "# World-model narrative — v122 (after Paper 109, 2026-11-29)", "# World-model narrative — v123 (after Paper 111, 2026-11-30)")
_narr109 = text("edit_narrative109.txt", T114).rstrip()
src = rep(src, _narr109, _narr109 + "\n\n" + text("edit_narrative111.txt").rstrip())
_src109 = text("edit_srcindex109.txt", T114).rstrip().lstrip("\n")
src = rep(src, _src109, _src109 + text("edit_srcindex111.txt").rstrip().lstrip("\n"))
_led109 = text("edit_ledger109.txt", T114).rstrip()
src = rep(src, _led109, _led109 + "\n" + text("edit_ledger111.txt").rstrip())
src = rep(src, "CLUSTERS (1214 canonical concepts after the claim filing of 2026-11-29)", "CLUSTERS (1231 canonical concepts after Paper 111)")
_cl109 = text("edit_clusterO109.txt", T114).rstrip()
src = rep(src, _cl109, _cl109 + "\n\n" + text("edit_clusterO111.txt").rstrip())
src = rep(src, "Paper 109's machines (Chapter\n126):", text("edit_machines111.txt").rstrip() + "\n\nPaper 109's machines (Chapter\n126):")
old_tally = text("edit_tally115.txt", P115/"texts").rstrip(); new_tally = text("edit_tally111.txt").rstrip()
src = rep(src, old_tally, new_tally)
src = rep(src, "held-text entry stands annotated with the\ncensus.", "held-text entry stands annotated with the\ncensus.\n" + text("edit_ref111.txt").rstrip())
src = rep(src, "and so on to 126.3.1 — 125 of them", "and so on to 127.3.1 — 126 of them")
next_old = "NEXT: the next restructuring pass\n(Pass #57) stands due at Paper 130\nor 1,240 canonical concepts,\nwhichever comes first; the next\npaper is Paper 110; questions\nstand open at Q491."
src = rep(src, next_old, text("edit_path111.txt").rstrip())
_res109 = text("edit_researchers109.txt", T114).rstrip()
src = rep(src, _res109, _res109 + text("edit_researchers111.txt").rstrip())
src = rep(src, "THE COUNT: 516 named researchers, six companies and two machine authors — 487\nacross the 109 papers and Fringe F001; 38 named for the studies", "THE COUNT: 518 named researchers, six companies and two machine authors — 489\nacross the 110 papers and Fringe F001; 38 named for the studies")
src = rep(src, "116 checks stand run", "117 checks stand run")
src = rep(src, "105, 106, 107 and 109, Studies S004,", "105, 106, 107, 109 and 111, Studies S004,")
_det109 = text("edit_detection109.txt", T114).rstrip()
src = rep(src, _det109, _det109 + " " + text("edit_detection111.txt").rstrip())
_skim109 = text("edit_skim109.txt", T114).rstrip()
src = rep(src, _skim109, _skim109 + "\n" + text("edit_skim111.txt").rstrip())
_draw109 = text("edit_drawing109.txt", T114).rstrip()
src = rep(src, _draw109, text("edit_drawing111.txt").rstrip() + "\n" + _draw109)
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
tail_anchor = '    ("section", """# 126.3.1 — References: the filtering and window-methods literature'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('""")', start) + len('""")')
tuples = "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + "," + tuples + src[close:]
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 111: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
