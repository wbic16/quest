#!/usr/bin/env python3
"""Paper 038 integration: anchored edits + structural inserts.
Mirrors integrate_p037.py. No restructure pass (536 < 560 and
Paper 038 < 042, the triggers set at Pass #24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p038/texts/"
T37 = "/home/hatch/workspace/thirst-quest/p037/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v51 (after Paper 037, 2026-11-24)",
    "# World-model narrative — v52 (after Paper 038, 2026-11-24)"))
a = body("edit_narrative37.txt", T37)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative38.txt")))
a = body("edit_srcindex37.txt", T37)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex38.txt")))
a = body("edit_ledger37.txt", T37)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger38.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (522 canonical concepts after Paper 037)",
    "CLUSTERS (536 canonical concepts after Paper 038)"))
a = """Standoff map for cluster AS
(1.2.509-1.2.522): foundations
1.3.361-1.3.363, defined word 1.3.364."""
edits.append(("E6 concept map AT", a, a + "\n\n" + body("edit_at38.txt")))
a = body("edit_foundations37.txt", T37)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations38.txt")))
a = "55.1.2; concept 1.2.516. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines38.txt")))
a = body("edit_tally37.txt", T37)
edits.append(("E9 tally", a, body("edit_tally38.txt")))
a = body("edit_ref37.txt", T37)
edits.append(("E10 reference append", a, a + "\n\n" + body("edit_ref38.txt")))
edits.append(("E11 standoff count",
    "and so on to 55.3.1 — 54 of them",
    "and so on to 56.3.1 — 55 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 042 or 560 canonical concepts;
questions stand open at Q185."""
edits.append(("E12 path", a, "\n\n" + body("edit_path38.txt")))
a = """the three questions (Q183-Q185). (Paper
037.)"""
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers38.txt")))
edits.append(("E14 count line",
    """THE COUNT: 164 named researchers and three companies — 125
across the 37 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 172 named researchers and three companies — 133
across the 38 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "45 checks stand run", "46 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032, 033, 034, 035, 036 and 037, Studies",
    "030, 031, 032, 033, 034, 035, 036, 037 and 038, Studies"))
a = """and it landed exact
on every count."""
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection38.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(523, 537))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = "".join(f'    ("scroll", """{body(f"f{n}.txt")}"""),\n' for n in (365, 366))
fnds += f'    ("scroll", """{body("w367.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch55_31.txt", T37)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch56_11.txt"), ("scroll", "ch56_12.txt"),
                 ("scroll", "ch56_13.txt"), ("scroll", "ch56_14.txt"),
                 ("scroll", "ch56_15.txt"), ("scroll", "ch56_16.txt"),
                 ("section", "ch56_21.txt"), ("scroll", "ch56_22.txt"),
                 ("section", "ch56_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 56 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
