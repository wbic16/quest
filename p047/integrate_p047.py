#!/usr/bin/env python3
"""Paper 047 integration: anchored edits + structural inserts.
Mirrors integrate_p046.py exactly. Ninth NETWORK taking-in
(queue rank 12, cited by Chapter 56): cluster AT extended, its
eighth paper. No foundation laid; Restructuring Pass #29 fires
(646 concepts, crossing the 640 line set at Pass #28; the paper
trigger, Paper 054, is not reached). The registry-proof leg is
the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p047/texts/"
T46 = "/home/hatch/workspace/thirst-quest/p046/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v60 (after Paper 046, 2026-11-24)",
    "# World-model narrative — v61 (after Paper 047, 2026-11-24)"))
a = body("edit_narrative46.txt", T46)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative47.txt")))
a = body("edit_srcindex46.txt", T46)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex47.txt")))
a = body("edit_ledger46.txt", T46)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger47.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (634 canonical concepts after Paper 046)",
    "CLUSTERS (646 canonical concepts after Paper 047)"))
a = """Standoff map for the extension
(1.2.623-1.2.634): no new foundation;
the extension stands on 1.3.36."""
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at47.txt")))
a = body("edit_foundations46.txt", T46)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations47.txt")))
a = """Home: 64.1.2; concepts
1.2.626, 1.2.631. [stated]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines47.txt")))
a = body("edit_tally46.txt", T46)
edits.append(("E9 tally", a, body("edit_tally47.txt")))
a = body("edit_ref46.txt", T46)
edits.append(("E10 reference append", a, a + " " + body("edit_ref47.txt")))
edits.append(("E11 standoff count",
    "and so on to 64.3.1 — 63 of them",
    "and so on to 65.3.1 — 64 of them"))
a = """NEXT: the next restructuring pass
falls due at Paper 054 or 640
canonical concepts; questions stand
open at Q221."""
edits.append(("E12 path", a, "\n\n" + body("edit_path47.txt")))
a = body("edit_researchers46.txt", T46).split("\n\n")[-1]
assert a.startswith("PAPER 046 — Lu Cheng"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers47.txt")))
edits.append(("E14 count line",
    """THE COUNT: 219 named researchers and three companies — 180
across the 46 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 221 named researchers and three companies — 182
across the 47 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "54 checks stand run", "55 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045 and 046, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046 and 047, Studies"))
a = body("edit_detection46.txt", T46)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection47.txt")))
anchor28 = "- Pass #28 (2026-11-24; Paper 045"
edits.append(("E17 pass29 log", anchor28, body("edit_pass29.txt") + "\n" + anchor28))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(635, 647))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch64_31.txt", T46)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch65_11.txt"), ("scroll", "ch65_12.txt"),
                 ("scroll", "ch65_13.txt"), ("scroll", "ch65_14.txt"),
                 ("scroll", "ch65_15.txt"), ("scroll", "ch65_16.txt"),
                 ("section", "ch65_21.txt"), ("scroll", "ch65_22.txt"),
                 ("section", "ch65_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 65 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
