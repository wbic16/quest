#!/usr/bin/env python3
"""Paper 037 integration: anchored edits + structural inserts.
Mirrors integrate_p036.py. Restructure Pass #24 fires (522 >= 520)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p037/texts/"
T36 = "/home/hatch/workspace/thirst-quest/p036/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v50 (after Paper 036, 2026-11-24)",
    "# World-model narrative — v51 (after Paper 037, 2026-11-24)"))
a = body("edit_narrative36.txt", T36)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative37.txt")))
a = body("edit_srcindex36.txt", T36)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex37.txt")))
a = body("edit_ledger36.txt", T36)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger37.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (508 canonical concepts after Paper 036)",
    "CLUSTERS (522 canonical concepts after Paper 037)"))
a = body("edit_ar36.txt", T36)
edits.append(("E6 concept map AS", a, a + "\n\n" + body("edit_as37.txt")))
a = "- Pass #23 (2026-11-23; Paper 035 filing; standing trigger"
edits.append(("E6b pass 24 log", a, body("edit_pass24.txt") + "\n\n" + a))
a = body("edit_foundations36.txt", T36)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations37.txt")))
a = "54.1.2; concepts 1.2.495, 1.2.507. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines37.txt")))
a = body("edit_tally36.txt", T36)
edits.append(("E9 tally", a, body("edit_tally37.txt")))
a = body("edit_ref36.txt", T36)
edits.append(("E10 reference append", a, a + "\n\n" + body("edit_ref37.txt")))
edits.append(("E11 standoff count",
    "and so on to 54.3.1 — 53 of them",
    "and so on to 55.3.1 — 54 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 040 or 520 canonical concepts;
questions stand open at Q182."""
edits.append(("E12 path", a, "\n\n" + body("edit_path37.txt")))
a = "(Q180-Q182). (Paper 036.)"
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers37.txt")))
edits.append(("E14 count line",
    """THE COUNT: 162 named researchers and three companies — 123
across the 36 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 164 named researchers and three companies — 125
across the 37 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "44 checks stand run", "45 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032, 033, 034, 035 and 036, Studies",
    "030, 031, 032, 033, 034, 035, 036 and 037, Studies"))
a = """not the Index: it under-prices the
machinery a full text holds, at every
distance, in one direction."""
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection37.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(509, 523))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = "".join(f'    ("scroll", """{body(f"f{n}.txt")}"""),\n' for n in (361, 362, 363))
fnds += f'    ("scroll", """{body("w364.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch54_31.txt", T36)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch55_11.txt"), ("scroll", "ch55_12.txt"),
                 ("scroll", "ch55_13.txt"), ("scroll", "ch55_14.txt"),
                 ("scroll", "ch55_15.txt"), ("scroll", "ch55_16.txt"),
                 ("section", "ch55_21.txt"), ("scroll", "ch55_22.txt"),
                 ("section", "ch55_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 55 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
