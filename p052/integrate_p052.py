#!/usr/bin/env python3
"""Paper 052 integration: anchored edits + structural inserts.
Mirrors integrate_p051.py line for line, plus E17 (the
restructure-pass log) from integrate_p050.py: Restructuring
Pass #32 falls due in this taking-in (708 canonical concepts
crosses the 700 line set at Pass #31) and is logged. The work
is a benchmark artifact (OpenCompass, 'AIME 2025'), queue rank
16, leg 13 of the network walk: cluster AY founded, its first
paper. No foundation laid, no word coined, so there is no
word insert. The registry-proof leg is the TLUF solver (Lean
exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p052/texts/"
T51 = "/home/hatch/workspace/thirst-quest/p051/texts/"
T50 = "/home/hatch/workspace/thirst-quest/p050/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v65 (after Paper 051, 2026-11-24)",
    "# World-model narrative — v66 (after Paper 052, 2026-11-24)"))
a = body("edit_narrative51.txt", T51)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative52.txt")))
a = body("edit_srcindex51.txt", T51)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex52.txt")))
a = body("edit_ledger51.txt", T51)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger52.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (696 canonical concepts after Paper 051)",
    "CLUSTERS (708 canonical concepts after Paper 052)"))
ax = body("edit_ax51.txt", T51)
a = ax[ax.index("Standoff map for the"):]
assert a.startswith("Standoff map for the"), a[:70]
edits.append(("E6 concept map AY founding", a, a + "\n\n" + body("edit_ay52.txt")))
a = body("edit_foundations51.txt", T51)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations52.txt")))
a51m = body("edit_machines51.txt", T51)
a = a51m[a51m.rfind("Home:"):]
assert a == "Home: 69.1.2; concept 1.2.694. [stated]", repr(a)
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines52.txt")))
a = body("edit_tally51.txt", T51)
edits.append(("E9 tally", a, body("edit_tally52.txt")))
a = body("edit_ref51.txt", T51)
edits.append(("E10 reference append", a, a + " " + body("edit_ref52.txt")))
edits.append(("E11 standoff count",
    "and so on to 69.3.1 — 68 of them",
    "and so on to 70.3.1 — 69 of them"))
a51p = body("edit_path51.txt", T51)
a = a51p[a51p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q241."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path52.txt")))
a = body("edit_researchers51.txt", T51).split("\n\n")[-1]
assert a.startswith("PAPER 051 — Max Tegmark"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers52.txt")))
edits.append(("E14 count line",
    """THE COUNT: 243 named researchers and three companies — 204
across the 51 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 243 named researchers and four companies — 204
across the 52 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "59 checks stand run", "60 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050 and 051, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051 and 052, Studies"))
a = body("edit_detection51.txt", T51)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection52.txt")))
p31 = body("edit_pass31.txt", T50)
anchor17 = p31[:60]
assert anchor17 == "- Pass #31 (2026-11-24; Paper 050\nfiling; standing trigger —", repr(anchor17)
edits.append(("E17 pass 32 log", anchor17, body("edit_pass32.txt") + "\n" + anchor17))
a = body("edit_drawing51.txt", T51)
edits.append(("E18 drawing", a, body("edit_drawing52.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(697, 709))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch69_31.txt", T51)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch70_11.txt"), ("scroll", "ch70_12.txt"),
                 ("scroll", "ch70_13.txt"), ("scroll", "ch70_14.txt"),
                 ("scroll", "ch70_15.txt"), ("scroll", "ch70_16.txt"),
                 ("section", "ch70_21.txt"), ("scroll", "ch70_22.txt"),
                 ("section", "ch70_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 70 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
