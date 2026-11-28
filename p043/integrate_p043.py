#!/usr/bin/env python3
"""Paper 043 integration: anchored edits + structural inserts.
Mirrors integrate_p042.py. Fourth NETWORK taking-in (queue rank 8,
cited by Chapter 56): extends cluster AT a fourth time.
No Restructuring Pass fires (599 canonical concepts, one short of
the 600 line set at Pass #26). No foundation, no defined word.
The registry-proof leg is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p043/texts/"
T42 = "/home/hatch/workspace/thirst-quest/p042/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v56 (after Paper 042, 2026-11-24)",
    "# World-model narrative — v57 (after Paper 043, 2026-11-24)"))
a = body("edit_narrative42.txt", T42)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative43.txt")))
a = body("edit_srcindex42.txt", T42)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex43.txt")))
a = body("edit_ledger42.txt", T42)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger43.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (587 canonical concepts after Paper 042)",
    "CLUSTERS (599 canonical concepts after Paper 043)"))
a = """Standoff map for the
extension (1.2.575-1.2.587): no new
foundation; the extension stands on
1.3.36."""
edits.append(("E6 concept map AT extension 4", a, a + "\n\n" + body("edit_at43.txt")))
a = body("edit_foundations42.txt", T42)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations43.txt")))
a = """concepts 1.2.579, 1.2.582, 1.2.583,
1.2.585. [stated]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines43.txt")))
a = body("edit_tally42.txt", T42)
edits.append(("E9 tally", a, body("edit_tally43.txt")))
a = body("edit_ref42.txt", T42)
edits.append(("E10 reference append", a, a + " " + body("edit_ref43.txt")))
edits.append(("E11 standoff count",
    "and so on to 60.3.1 — 59 of them",
    "and so on to 61.3.1 — 60 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 048 or 600 canonical concepts;
questions stand open at Q205."""
edits.append(("E12 path", a, "\n\n" + body("edit_path43.txt")))
a = body("edit_researchers42.txt", T42).split("\n\n")[-1]
assert a.startswith("PAPER 042 — Bryan Dai"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers43.txt")))
edits.append(("E14 count line",
    """THE COUNT: 204 named researchers and three companies — 165
across the 42 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 207 named researchers and three companies — 168
across the 43 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "50 checks stand run", "51 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041 and 042, Studies",
    "038, 039, 040, 041, 042 and 043, Studies"))
a = body("edit_detection42.txt", T42)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection43.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(588, 600))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch60_31.txt", T42)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch61_11.txt"), ("scroll", "ch61_12.txt"),
                 ("scroll", "ch61_13.txt"), ("scroll", "ch61_14.txt"),
                 ("scroll", "ch61_15.txt"), ("scroll", "ch61_16.txt"),
                 ("section", "ch61_21.txt"), ("scroll", "ch61_22.txt"),
                 ("section", "ch61_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 61 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
