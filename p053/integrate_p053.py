#!/usr/bin/env python3
"""Paper 053 integration: anchored edits + structural inserts.
Mirrors integrate_p052.py line for line, including E17 (the
restructure-pass log): Restructuring Pass #33 falls due in
this taking-in (721 canonical concepts crosses the 720 line
set at Pass #32) and is logged. The work is a flagship
model-family technical report (Qwen Team, 'Qwen3 Technical
Report'), queue rank 17, leg 14 of the network walk: cluster
AZ founded, its first paper, and cluster J crossed for the
first time. No foundation laid, no word coined, so there is
no word insert. The registry-proof leg is the TLUF solver
(Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p053/texts/"
T52 = "/home/hatch/workspace/thirst-quest/p052/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v66 (after Paper 052, 2026-11-24)",
    "# World-model narrative — v67 (after Paper 053, 2026-11-24)"))
a = body("edit_narrative52.txt", T52)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative53.txt")))
a = body("edit_srcindex52.txt", T52)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex53.txt")))
a = body("edit_ledger52.txt", T52)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger53.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (708 canonical concepts after Paper 052)",
    "CLUSTERS (721 canonical concepts after Paper 053)"))
ay = body("edit_ay52.txt", T52)
a = ay[ay.index("Standoff map for the"):]
assert a.startswith("Standoff map for the"), a[:70]
edits.append(("E6 concept map AZ founding", a, a + "\n\n" + body("edit_az53.txt")))
a = body("edit_foundations52.txt", T52)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations53.txt")))
a52m = body("edit_machines52.txt", T52)
a = a52m[a52m.rfind("Home:"):]
assert a.startswith("Home: 70.1.2; concepts 1.2.700, 1.2.703,"), repr(a)
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines53.txt")))
a = body("edit_tally52.txt", T52)
edits.append(("E9 tally", a, body("edit_tally53.txt")))
a = body("edit_ref52.txt", T52)
edits.append(("E10 reference append", a, a + " " + body("edit_ref53.txt")))
edits.append(("E11 standoff count",
    "and so on to 70.3.1 — 69 of them",
    "and so on to 71.3.1 — 70 of them"))
a52p = body("edit_path52.txt", T52)
a = a52p[a52p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q245."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path53.txt")))
a = body("edit_researchers52.txt", T52).split("\n\n")[-1]
assert a.startswith("PAPER 052 — OpenCompass"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers53.txt")))
edits.append(("E14 count line",
    """THE COUNT: 243 named researchers and four companies — 204
across the 52 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 243 named researchers and five companies — 204
across the 53 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "60 checks stand run", "61 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051 and 052, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052 and 053, Studies"))
p32 = body("edit_pass32.txt", T52)
anchor17 = p32[:60]
assert anchor17.startswith("- Pass #32 (2026-11-24; Paper 052"), repr(anchor17)
edits.append(("E17 pass 33 log", anchor17, body("edit_pass33.txt") + "\n" + anchor17))
a = body("edit_drawing52.txt", T52)
edits.append(("E18 drawing", a, body("edit_drawing53.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(709, 722))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch70_31.txt", T52)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch71_11.txt"), ("scroll", "ch71_12.txt"),
                 ("scroll", "ch71_13.txt"), ("scroll", "ch71_14.txt"),
                 ("scroll", "ch71_15.txt"), ("scroll", "ch71_16.txt"),
                 ("section", "ch71_21.txt"), ("scroll", "ch71_22.txt"),
                 ("section", "ch71_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 71 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
