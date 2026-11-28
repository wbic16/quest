#!/usr/bin/env python3
"""Paper 107 integration into build_research_phext.py. Mirrors integrate_p111.py.
Entering builder sha256 must equal EXPECTED_SHA (re-verified at run time —
single-writer discipline: any drift not made by this pass is a STOP)."""
import hashlib, sys
from pathlib import Path
RT = Path.home()/"workspace"/"research-tracker"
P111 = Path.home()/"workspace"/"thirst-quest"/"p111"
P113 = Path.home()/"workspace"/"thirst-quest"/"p113"
BUILDER = RT/"build_research_phext.py"
EXPECTED_SHA = "2e16d53ddcfcd4f1fd74f4a6f2bb4c364a347ff24b39dc3ffa85e9b9588124ae"
digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA: sys.exit(f"STOP: builder hash {digest} != {EXPECTED_SHA}")
src = BUILDER.read_text(encoding="utf-8")
T = P113/"texts"; T111 = P111/"texts"
def text(name, base=T): return (base/name).read_text(encoding="utf-8")
def count(hay, needle):
    n = hay.count(needle); assert n==1, f"anchor {n}x: {needle[:70]!r}"; return n
def rep(s, old, new): count(s, old); return s.replace(old, new, 1)

CH=[]
for kind,sec,fname in [("chapter","1.1","ch125_11.txt"),("scroll","1.2","ch125_12.txt"),("scroll","1.3","ch125_13.txt"),("scroll","1.4","ch125_14.txt"),("scroll","1.5","ch125_15.txt"),("scroll","1.6","ch125_16.txt"),("section","2.1","ch125_21.txt"),("scroll","2.2","ch125_22.txt"),("section","3.1","ch125_31.txt")]:
    CH.append((kind,sec,text(fname).rstrip()))
CONCEPTS=[(n, text(f"c{n}.txt").rstrip()) for n in range(1193,1202)]

src = rep(src, "# World-model narrative — v120 (after Paper 106, 2026-11-26)", "# World-model narrative — v121 (after Paper 107, 2026-11-28)")
# narrative append
_narr106 = text("edit_narrative106.txt", T111).rstrip()
src = rep(src, _narr106, _narr106 + "\n\n" + text("edit_narrative107.txt").rstrip())
# source index append (tight join, as at Paper 106)
_src106 = text("edit_srcindex106.txt", T111).rstrip().lstrip("\n")
src = rep(src, _src106, _src106 + text("edit_srcindex107.txt").rstrip().lstrip("\n"))
# ledger append at 1.1.4 tail
_led106 = text("edit_ledger106.txt", T111).rstrip()
src = rep(src, _led106, _led106 + "\n" + text("edit_ledger107.txt").rstrip())
# clusters header
src = rep(src, "CLUSTERS (1192 canonical concepts after Paper 106)", "CLUSTERS (1201 canonical concepts after Paper 107)")
# cluster O addendum, paragraph-separated before Cluster P
src = rep(src, "ground is sound before BH runs.\n\nCluster P — reasoning", "ground is sound before BH runs.\n\n" + text("edit_clusterO107.txt").rstrip() + "\n\nCluster P — reasoning")
# machines prepend
src = rep(src, "Paper 106's machines (Chapter\n124),", text("edit_machines107.txt").rstrip() + "\nPaper 106's machines (Chapter\n124),")
# tally replacement (live form verified identical to edit_tally106.txt)
old_tally = text("edit_tally106.txt", T111).rstrip(); new_tally = text("edit_tally107.txt").rstrip()
src = rep(src, old_tally, new_tally)
# references append (1.5.4), long frontier narrative
src = rep(src, "continuing the frontier sequence from Paper 104's 1,015-1,098; the would-be pool now stands at 1,141.",
          "continuing the frontier sequence from Paper 104's 1,015-1,098; the would-be pool now stands at 1,141.\n" + text("edit_ref107.txt").rstrip())
# references append (1.5.4), wrapped companion listing, tight join before Paper 023
src = rep(src, "105's frontier census supplied by\nRestructuring Pass #55.",
          "105's frontier census supplied by\nRestructuring Pass #55." + text("edit_ref107b.txt").rstrip())
# standoff line (advances past the one-chapter lag Paper 106's filing left)
src = rep(src, "and so on to 123.3.1 — 122 of them", "and so on to 125.3.1 — 124 of them")
# path: entry 37 replaces the live NEXT block
next_old = ("NEXT: the next restructuring pass (Pass #56)\nfalls due at Paper 130 or 1,200 canonical\nconcepts; the next paper is Paper 107;\nquestions stand open at Q485.")
src = rep(src, next_old, text("edit_path107.txt").rstrip())
# researchers append (tight join, as at Paper 106)
_res106 = text("edit_researchers106.txt", T111).rstrip()
src = rep(src, _res106, _res106 + text("edit_researchers107.txt").rstrip())
src = rep(src, "THE COUNT: 512 named researchers, six companies and two machine authors — 483\nacross the 106 papers and Fringe F001; 38 named for the studies", "THE COUNT: 514 named researchers, six companies and two machine authors — 485\nacross the 107 papers and Fringe F001; 38 named for the studies")
src = rep(src, "114 checks stand run", "115 checks stand run")
src = rep(src, "105 and 106, Studies S004,", "105, 106 and 107, Studies S004,")
# detection append (author-case series, one-space join as at Paper 106)
_det106 = text("edit_detection106.txt", T111).rstrip()
src = rep(src, _det106, _det106 + " " + text("edit_detection107.txt").rstrip())
# skim append at the detection list's tail
src = rep(src, "both filings'\nintervals cover.", "both filings'\nintervals cover." + text("edit_skim107.txt").rstrip())
# drawing prepend
_draw106 = text("edit_drawing106.txt", T111).rstrip()
src = rep(src, _draw106, text("edit_drawing107.txt").rstrip() + "\n" + _draw106)
# concepts before Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)
# chapter tuples after 124.3.1
tail_anchor = '    ("section", """# 124.3.1 — References and'
count(src, tail_anchor)
start = src.index(tail_anchor); close = src.index('""")', start) + len('""")')
tuples = "".join(f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + "," + tuples + src[close:]
BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 107: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:", hashlib.sha256(BUILDER.read_bytes()).hexdigest())
