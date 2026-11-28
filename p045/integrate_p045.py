#!/usr/bin/env python3
"""Paper 045 integration: anchored edits + structural inserts.
Mirrors integrate_p044.py. Sixth NETWORK taking-in (queue
rank 10, cited by Chapter 56): founds cluster AV — the
denoising trajectory. Restructuring Pass #28 fires (622
canonical concepts, the 620-concept line set at Pass #27).
One foundation laid: flow matching (1.3.372). The
registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p045/texts/"
T44 = "/home/hatch/workspace/thirst-quest/p044/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v58 (after Paper 044, 2026-11-24)",
    "# World-model narrative — v59 (after Paper 045, 2026-11-24)"))
a = body("edit_narrative44.txt", T44)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative45.txt")))
a = body("edit_srcindex44.txt", T44)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex45.txt")))
a = body("edit_ledger44.txt", T44)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger45.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (610 canonical concepts after Paper 044)",
    "CLUSTERS (622 canonical concepts after Paper 045)"))
a = """Standoff map for cluster AU
(1.2.561-1.2.574): foundation 1.3.370."""
edits.append(("E6 concept map AV founding", a, a + "\n\n" + body("edit_av45.txt")))
a = body("edit_foundations44.txt", T44)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations45.txt")))
a = """Home: 62.1.2; concepts
1.2.601, 1.2.606. [stated]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines45.txt")))
a = body("edit_tally44.txt", T44)
edits.append(("E9 tally", a, body("edit_tally45.txt")))
a = body("edit_ref44.txt", T44)
edits.append(("E10 reference append", a, a + " " + body("edit_ref45.txt")))
edits.append(("E11 standoff count",
    "and so on to 62.3.1 — 61 of them",
    "and so on to 63.3.1 — 62 of them"))
a = """NEXT: the next restructuring pass falls
due at Paper 051 or 620 canonical
concepts; questions stand open at Q213."""
edits.append(("E12 path", a, "\n\n" + body("edit_path45.txt")))
a = body("edit_researchers44.txt", T44).split("\n\n")[-1]
assert a.startswith("PAPER 044 — Xia Ning"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers45.txt")))
edits.append(("E14 count line",
    """THE COUNT: 210 named researchers and three companies — 171
across the 44 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 217 named researchers and three companies — 178
across the 45 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "52 checks stand run", "53 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043 and 044, Studies",
    "038, 039, 040, 041, 042, 043, 044 and 045, Studies"))
a = body("edit_detection44.txt", T44)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection45.txt")))
a = "- Pass #27 (2026-11-24; Paper 044"
edits.append(("E17 pass 28 log", a, body("edit_pass28.txt") + "\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(611, 623))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f372.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch62_31.txt", T44)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch63_11.txt"), ("scroll", "ch63_12.txt"),
                 ("scroll", "ch63_13.txt"), ("scroll", "ch63_14.txt"),
                 ("scroll", "ch63_15.txt"), ("scroll", "ch63_16.txt"),
                 ("section", "ch63_21.txt"), ("scroll", "ch63_22.txt"),
                 ("section", "ch63_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 63 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
