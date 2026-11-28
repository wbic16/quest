#!/usr/bin/env python3
"""Paper 059 integration: anchored edits + structural inserts.
Mirrors integrate_p058.py line for line, plus E17 (the
restructuring-pass log — Pass #36 falls due this pass, as
E17 did for Pass #35 in integrate_p057.py). The work is
Karras, Aittala, Kynkäänniemi, Lehtinen, Aila & Laine,
'Guiding a Diffusion Model with a Bad Version of Itself'
(arXiv:2406.02507v3), queue rank 23, leg 20 of the network
walk — the walk's seventh pre-processed pass: cluster AV
extended (its second paper), cluster J weighed on the
steering/verdict distinction and not joined, Restructuring
Pass #36 run in-pass (783 concepts crossing the 780 line),
no foundation laid, no word coined. The registry-proof leg
is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p059/texts/"
T58 = "/home/hatch/workspace/thirst-quest/p058/texts/"
T57 = "/home/hatch/workspace/thirst-quest/p057/texts/"
T56 = "/home/hatch/workspace/thirst-quest/p056/texts/"
T55 = "/home/hatch/workspace/thirst-quest/p055/texts/"
T54 = "/home/hatch/workspace/thirst-quest/p054/texts/"
T53 = "/home/hatch/workspace/thirst-quest/p053/texts/"
T52 = "/home/hatch/workspace/thirst-quest/p052/texts/"
T45 = "/home/hatch/workspace/thirst-quest/p045/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v72 (after Paper 058, 2026-11-25)",
    "# World-model narrative — v73 (after Paper 059, 2026-11-25)"))
a = body("edit_narrative58.txt", T58)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative59.txt")))
a = body("edit_srcindex58.txt", T58)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex59.txt")))
a = body("edit_ledger58.txt", T58)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger59.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (775 canonical concepts after Paper 058)",
    "CLUSTERS (783 canonical concepts after Paper 059)"))
a = body("edit_av45.txt", T45)
edits.append(("E6 concept map AV extension", a, a + "\n\n" + body("edit_av59.txt")))
a = body("edit_foundations58.txt", T58)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations59.txt")))
a58m = body("edit_machines58.txt", T58)
a = a58m[a58m.rfind("Home:"):]
assert a.startswith("Home: 76.1.2; concepts 1.2.700,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines59.txt")))
a = body("edit_tally58.txt", T58)
edits.append(("E9 tally", a, body("edit_tally59.txt")))
a = body("edit_ref58.txt", T58)
edits.append(("E10 reference append", a, a + " " + body("edit_ref59.txt")))
edits.append(("E11 standoff count",
    "and so on to 76.3.1 — 75 of them",
    "and so on to 77.3.1 — 76 of them"))
a58p = body("edit_path58.txt", T58)
a = a58p[a58p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q270."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path59.txt")))
a58r = body("edit_researchers58.txt", T58)
a = a58r[a58r.rfind("The\nauthor check (#66, 76.1.6) finds no"):]
assert a.startswith("The\nauthor check (#66, 76.1.6) finds no") and a.endswith("archive."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers59.txt")))
edits.append(("E14 count line",
    """THE COUNT: 301 named researchers and six companies — 262
across the 58 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 307 named researchers and six companies — 268
across the 59 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "66 checks stand run", "67 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055, 056, 057 and 058, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055, 056, 057, 058 and 059, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57) + "\n\n"
     + body("edit_detection58.txt", T58))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection59.txt")))
p35 = body("edit_pass35.txt", T57)
anchor17 = p35[:60]
assert anchor17.startswith("- Pass #35 (2026-11-25; Paper 057"), repr(anchor17)
edits.append(("E17 pass 36 log", anchor17, body("edit_pass36.txt") + "\n" + anchor17))
a = body("edit_drawing58.txt", T58)
edits.append(("E18 drawing", a, body("edit_drawing59.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(776, 784))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch76_31.txt", T58)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch77_11.txt"), ("scroll", "ch77_12.txt"),
                 ("scroll", "ch77_13.txt"), ("scroll", "ch77_14.txt"),
                 ("scroll", "ch77_15.txt"), ("scroll", "ch77_16.txt"),
                 ("section", "ch77_21.txt"), ("scroll", "ch77_22.txt"),
                 ("section", "ch77_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 77 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
