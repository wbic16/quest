#!/usr/bin/env python3
"""Paper 050 integration: anchored edits + structural inserts.
Mirrors integrate_p049.py, plus its E18 (the drawing paragraph
at 1.4.1, prepended newest-first) and the foundation-insert
pattern used here to lay one foundation (RASP-L, 1.3.374).
Twelfth NETWORK taking-in (queue rank 15, cited by Chapter
56): cluster AT extended, its tenth paper — the Fan–Lee
line's length-generalization ancestor, filed after its
descendant (LOTUS, Chapter 61). Restructuring Pass #31 FIRES:
682 canonical concepts crosses the 680 line set at Pass #30.
The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p050/texts/"
T49 = "/home/hatch/workspace/thirst-quest/p049/texts/"
T48 = "/home/hatch/workspace/thirst-quest/p048/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v63 (after Paper 049, 2026-11-24)",
    "# World-model narrative — v64 (after Paper 050, 2026-11-24)"))
a = body("edit_narrative49.txt", T49)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative50.txt")))
a = body("edit_srcindex49.txt", T49)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex50.txt")))
a = body("edit_ledger49.txt", T49)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger50.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (670 canonical concepts after Paper 049)",
    "CLUSTERS (682 canonical concepts after Paper 050)"))
a48 = body("edit_at48.txt", T48)
a = a48[a48.find("Standoff map for the extension"):]
assert a.startswith("Standoff map for the extension\n(1.2.647-1.2.658)"), a[:70]
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at50.txt")))
a = body("edit_foundations49.txt", T49)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations50.txt")))
a49m = body("edit_machines49.txt", T49)
a = a49m[a49m.rfind("Home: 67.1.2;"):]
assert a == "Home: 67.1.2;\nconcept 1.2.660. [synthesis]", repr(a)
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines50.txt")))
a = body("edit_tally49.txt", T49)
edits.append(("E9 tally", a, body("edit_tally50.txt")))
a = body("edit_ref49.txt", T49)
edits.append(("E10 reference append", a, a + " " + body("edit_ref50.txt")))
edits.append(("E11 standoff count",
    "and so on to 67.3.1 — 66 of them",
    "and so on to 68.3.1 — 67 of them"))
a49p = body("edit_path49.txt", T49)
a = a49p[a49p.find("NEXT:"):]
assert a.startswith("NEXT:\nthe next restructuring pass falls due") and a.endswith("Q233."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path50.txt")))
a = body("edit_researchers49.txt", T49).split("\n\n")[-1]
assert a.startswith("PAPER 049 — Xiaoyu Shen"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers50.txt")))
edits.append(("E14 count line",
    """THE COUNT: 240 named researchers and three companies — 201
across the 49 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 242 named researchers and three companies — 203
across the 50 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "57 checks stand run", "58 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048 and 049, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049 and 050, Studies"))
a = body("edit_detection49.txt", T49)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection50.txt")))
a = "- Pass #30 (2026-11-24; Paper 049\nfiling; standing trigger — the"
edits.append(("E17 pass31 log", a, body("edit_pass31.txt") + "\n\n" + a))
a = body("edit_drawing49.txt", T49)
edits.append(("E18 drawing", a, body("edit_drawing50.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(671, 683))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnd = f'    ("scroll", """{body("f374.txt")}"""),\n'
src = src.replace(marker2, fnd + "   " + marker2, 1); print("ok foundation insert")
tail_txt = body("ch67_31.txt", T49)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch68_11.txt"), ("scroll", "ch68_12.txt"),
                 ("scroll", "ch68_13.txt"), ("scroll", "ch68_14.txt"),
                 ("scroll", "ch68_15.txt"), ("scroll", "ch68_16.txt"),
                 ("section", "ch68_21.txt"), ("scroll", "ch68_22.txt"),
                 ("section", "ch68_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 68 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
