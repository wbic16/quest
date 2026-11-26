#!/usr/bin/env python3
"""Paper 105 integration into build_research_phext.py. Mirrors integrate_p109.py."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P109 = Path.home()/"workspace"/"thirst-quest"/"p109"
P110 = Path.home()/"workspace"/"thirst-quest"/"p110"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "7b2c2a1ccd3c5556e73e404de37fbca8ad10ca79b5f261b8283d4d975d646a9b"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P110/"texts"; T109 = P109/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[]
for kind,sec,fname in [("chapter","1.1","ch123_11.txt"),("scroll","1.2","ch123_12.txt"),("scroll","1.3","ch123_13.txt"),("scroll","1.4","ch123_14.txt"),("scroll","1.5","ch123_15.txt"),("scroll","1.6","ch123_16.txt"),("section","2.1","ch123_21.txt"),("scroll","2.2","ch123_22.txt"),("section","3.1","ch123_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1146,1156)]

src = rep(src, "# World-model narrative — v118 (after Paper 104, 2026-11-26)", "# World-model narrative — v119 (after Paper 105, 2026-11-26)")
# narrative append: anchor on Paper 104 paragraph's tail (from built phext)
old_narr_tail = "Cluster BB is\nfounded — the book's first\nquantum-gravity country."
src = rep(src, old_narr_tail, old_narr_tail + "\n\n" + text("edit_narrative105.txt").rstrip())
# source index append
_src104 = text("edit_srcindex104.txt", T109).rstrip().lstrip("\n")
src = rep(src, _src104, _src104 + text("edit_srcindex105.txt").rstrip().lstrip("\n"))
# ledger append at 1.1.4 tail (Paper 102 entry ending)
src = rep(src, "by one; no restructuring pass falls due.\n", "by one; no restructuring pass falls due.\n" + text("edit_ledger105.txt").rstrip() + "\n")
# clusters header
src = rep(src, "CLUSTERS (1145 canonical concepts after Paper 104)", "CLUSTERS (1155 canonical concepts after Paper 105)")
# cluster O addendum at the end of the PAPER 012 paragraph
src = rep(src, "which the price at a signal can sit far below.", "which the price at a signal can sit far below." + text("edit_clusterO105.txt").rstrip())
# machines prepend
src = rep(src, "Paper 104's machines (Chapter\n122):", text("edit_machines105.txt").rstrip() + "\nPaper 104's machines (Chapter\n122):")
# tally replacement
old_tally = text("edit_tally104.txt", T109).rstrip(); new_tally = text("edit_tally105.txt").rstrip()
# Pass #54 may have edited the tally's last lines; fall back to first-line anchor handled by caller if this fails
src = rep(src, old_tally, new_tally)
# references append (1.5.4)
src = rep(src, text("edit_ref104.txt", T109).rstrip(), text("edit_ref104.txt", T109).rstrip() + text("edit_ref105.txt").rstrip())
# standoff line
src = rep(src, "and so on to 122.3.1 — 121 of them", "and so on to 123.3.1 — 122 of them")
# path: replace NEXT block (post-Pass-54 form)
next_old = ("NEXT: the next restructuring pass (Pass #55)\nfalls due at Paper 130 or 1,160 canonical\nconcepts; the next paper is Paper 105;\nquestions stand open at Q477.")
src = rep(src, next_old, text("edit_path105.txt").rstrip())
# researchers append + count line
src = rep(src, text("edit_researchers104.txt", T109).rstrip(), text("edit_researchers104.txt", T109).rstrip() + text("edit_researchers105.txt").rstrip())
src = rep(src, "THE COUNT: 510 named researchers, six companies and one machine author — 481\nacross the 104 papers and Fringe F001; 38 named for the studies", "THE COUNT: 511 named researchers, six companies and one machine author — 482\nacross the 105 papers and Fringe F001; 38 named for the studies")
src = rep(src, "112 checks stand run", "113 checks stand run")
src = rep(src, "100, 101, 102, 103 and 104, Studies S004,", "100, 101, 102, 103, 104 and 105, Studies S004,")
# detection append
src = rep(src, text("edit_detection104.txt", T109).rstrip(), text("edit_detection104.txt", T109).rstrip() + text("edit_detection105.txt").rstrip())
# drawing prepend
src = rep(src, text("edit_drawing104.txt", T109).rstrip(), text("edit_drawing105.txt").rstrip() + "\n" + text("edit_drawing104.txt", T109).rstrip())
# concepts before Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
# chapter tuples after 122.3.1
tail_anchor = '    ("section", """# 122.3.1 — References (84): the gravity literature entire'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('"""),', start) + len('"""),')
tuples = "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + tuples + src[close:]
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 105: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
