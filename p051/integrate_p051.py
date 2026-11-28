#!/usr/bin/env python3
"""Paper 051 integration: anchored edits + structural inserts.
Mirrors integrate_p050.py exactly. Will-posted taking-in (the
Math Tree link, MOAT 2026-11-24), filed at first strings under
Will's direction: cluster AX founded, its first paper. No
restructuring pass falls due (696 canonical concepts stands
short of the 700 line set at Pass #31), so there is no E17.
The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p051/texts/"
T50 = "/home/hatch/workspace/thirst-quest/p050/texts/"
T49 = "/home/hatch/workspace/thirst-quest/p049/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v64 (after Paper 050, 2026-11-24)",
    "# World-model narrative — v65 (after Paper 051, 2026-11-24)"))
a = body("edit_narrative50.txt", T50)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative51.txt")))
a = body("edit_srcindex50.txt", T50)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex51.txt")))
a = body("edit_ledger50.txt", T50)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger51.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (682 canonical concepts after Paper 050)",
    "CLUSTERS (696 canonical concepts after Paper 051)"))
aw = body("edit_aw49.txt", T49)
a = aw[aw.index("Standoff map for the founding"):]
assert a.startswith("Standoff map for the founding\n(1.2.659-1.2.670)"), a[:70]
assert a.endswith("1.2.523 and 1.2.524."), a[-70:]
edits.append(("E6 concept map AX founding", a, a + "\n\n" + body("edit_ax51.txt")))
a = body("edit_foundations50.txt", T50)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations51.txt")))
a50m = body("edit_machines50.txt", T50)
a = a50m[a50m.rfind("Home:"):]
assert a == "Home:\n68.1.2; concepts 1.2.676, 1.2.677,\n1.2.678. [stated]", repr(a)
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines51.txt")))
a = body("edit_tally50.txt", T50)
edits.append(("E9 tally", a, body("edit_tally51.txt")))
a = body("edit_ref50.txt", T50)
edits.append(("E10 reference append", a, a + " " + body("edit_ref51.txt")))
edits.append(("E11 standoff count",
    "and so on to 68.3.1 — 67 of them",
    "and so on to 69.3.1 — 68 of them"))
a50p = body("edit_path50.txt", T50)
a = a50p[a50p.find("NEXT:"):]
assert a.startswith("NEXT: the next\nrestructuring pass falls due") and a.endswith("Q237."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path51.txt")))
a = body("edit_researchers50.txt", T50).split("\n\n")[-1]
assert a.startswith("PAPER 050 — Kangwook Lee"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers51.txt")))
edits.append(("E14 count line",
    """THE COUNT: 242 named researchers and three companies — 203
across the 50 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 243 named researchers and three companies — 204
across the 51 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "58 checks stand run", "59 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049 and 050, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050 and 051, Studies"))
a = body("edit_detection50.txt", T50)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection51.txt")))
a = body("edit_drawing50.txt", T50)
edits.append(("E18 drawing", a, body("edit_drawing51.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(683, 697))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
wrd = f'    ("scroll", """{body("w375.txt")}"""),\n'
src = src.replace(marker2, wrd + "   " + marker2, 1); print("ok word insert")
tail_txt = body("ch68_31.txt", T50)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch69_11.txt"), ("scroll", "ch69_12.txt"),
                 ("scroll", "ch69_13.txt"), ("scroll", "ch69_14.txt"),
                 ("scroll", "ch69_15.txt"), ("scroll", "ch69_16.txt"),
                 ("section", "ch69_21.txt"), ("scroll", "ch69_22.txt"),
                 ("section", "ch69_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 69 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
