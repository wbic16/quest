#!/usr/bin/env python3
"""Paper 049 integration: anchored edits + structural inserts.
Mirrors integrate_p048.py, plus its E17 (Restructuring Pass #30
FIRES: 670 canonical concepts crosses the 660 line set at Pass
#29) and the foundation-insert pattern of integrate_p044.py,
used here to lay one defined word (de-linguistified, 1.3.373).
Eleventh NETWORK taking-in (queue rank 14, cited by Chapter
56): cluster AW founded, its first paper — the latent-CoT
field surveyed whole. No foundation laid; one word coined.
The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p049/texts/"
T48 = "/home/hatch/workspace/thirst-quest/p048/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v62 (after Paper 048, 2026-11-24)",
    "# World-model narrative — v63 (after Paper 049, 2026-11-24)"))
a = body("edit_narrative48.txt", T48)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative49.txt")))
a = body("edit_srcindex48.txt", T48)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex49.txt")))
a = body("edit_ledger48.txt", T48)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger49.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (658 canonical concepts after Paper 048)",
    "CLUSTERS (670 canonical concepts after Paper 049)"))
a48 = body("edit_at48.txt", T48)
a = a48[a48.find("Standoff map for the extension"):]
assert a.startswith("Standoff map for the extension\n(1.2.647-1.2.658)"), a[:70]
edits.append(("E6 concept map AW founding", a, a + "\n\n" + body("edit_aw49.txt")))
a = body("edit_foundations48.txt", T48)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations49.txt")))
a48m = body("edit_machines48.txt", T48)
a = a48m[a48m.rfind("Home: 66.1.2; concepts 1.2.648,"):]
assert a == "Home: 66.1.2; concepts 1.2.648,\n1.2.650. [stated]", repr(a)
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines49.txt")))
a = body("edit_tally48.txt", T48)
edits.append(("E9 tally", a, body("edit_tally49.txt")))
a = body("edit_ref48.txt", T48)
edits.append(("E10 reference append", a, a + " " + body("edit_ref49.txt")))
edits.append(("E11 standoff count",
    "and so on to 66.3.1 — 65 of them",
    "and so on to 67.3.1 — 66 of them"))
a48p = body("edit_path48.txt", T48)
a = a48p[a48p.find("NEXT:"):]
assert a.startswith("NEXT:\nthe next restructuring pass falls due") and a.endswith("Q229."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path49.txt")))
a = body("edit_researchers48.txt", T48).split("\n\n")[-1]
assert a.startswith("PAPER 048 — Tom Goldstein"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers49.txt")))
edits.append(("E14 count line",
    """THE COUNT: 230 named researchers and three companies — 191
across the 48 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 240 named researchers and three companies — 201
across the 49 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "56 checks stand run", "57 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047 and 048, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048 and 049, Studies"))
a = body("edit_detection48.txt", T48)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection49.txt")))
a = "- Pass #29 (2026-11-24; Paper 047\nfiling; standing trigger — the"
edits.append(("E17 pass30 log", a, body("edit_pass30.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(659, 671))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
wrd = f'    ("scroll", """{body("w373.txt")}"""),\n'
src = src.replace(marker2, wrd + "   " + marker2, 1); print("ok word insert")
tail_txt = body("ch66_31.txt", T48)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch67_11.txt"), ("scroll", "ch67_12.txt"),
                 ("scroll", "ch67_13.txt"), ("scroll", "ch67_14.txt"),
                 ("scroll", "ch67_15.txt"), ("scroll", "ch67_16.txt"),
                 ("section", "ch67_21.txt"), ("scroll", "ch67_22.txt"),
                 ("section", "ch67_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 67 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
