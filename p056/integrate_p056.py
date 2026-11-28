#!/usr/bin/env python3
"""Paper 056 integration: anchored edits + structural inserts.
Mirrors integrate_p055.py. The work is DoLa (Chuang, Xie, Luo,
Kim, Glass & He, 'DoLa: Decoding by Contrasting Layers
Improves Factuality in Large Language Models',
arXiv:2309.03883v1), queue rank 20, leg 17 of the network
walk — the walk's third pre-processed pass: cluster AT
extended (its thirteenth paper), cluster J weighed and not
joined, no foundation laid, no word coined, no restructuring
(the count reaches 756, under the 760 line). The ancestor is
filed after its descendants: ALW (Chapter 72) descends from
DoLa, and LoopCD's line cited it from Chapter 56. The
registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p056/texts/"
T55 = "/home/hatch/workspace/thirst-quest/p055/texts/"
T54 = "/home/hatch/workspace/thirst-quest/p054/texts/"
T53 = "/home/hatch/workspace/thirst-quest/p053/texts/"
T52 = "/home/hatch/workspace/thirst-quest/p052/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v69 (after Paper 055, 2026-11-24)",
    "# World-model narrative — v70 (after Paper 056, 2026-11-24)"))
a = body("edit_narrative55.txt", T55)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative56.txt")))
a = body("edit_srcindex55.txt", T55)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex56.txt")))
a = body("edit_ledger55.txt", T55)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger56.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (745 canonical concepts after Paper 055)",
    "CLUSTERS (756 canonical concepts after Paper 056)"))
a55at = body("edit_at55.txt", T55)
a = a55at[a55at.find("Standoff map for the extension"):]
assert a.startswith("Standoff map for the extension\n(1.2.733-1.2.745)"), repr(a[:60])
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at56.txt")))
a = body("edit_foundations55.txt", T55)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations56.txt")))
a55m = body("edit_machines55.txt", T55)
a = a55m[a55m.rfind("Home:"):]
assert a.startswith("Home:\n73.1.2; concepts 1.2.735,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines56.txt")))
a = body("edit_tally55.txt", T55)
edits.append(("E9 tally", a, body("edit_tally56.txt")))
a = body("edit_ref55.txt", T55)
edits.append(("E10 reference append", a, a + " " + body("edit_ref56.txt")))
edits.append(("E11 standoff count",
    "and so on to 73.3.1 — 72 of them",
    "and so on to 74.3.1 — 73 of them"))
a55p = body("edit_path55.txt", T55)
a = a55p[a55p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q258."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path56.txt")))
a = body("edit_researchers55.txt", T55).split("\n\n")[-1]
assert a.startswith("PAPER 055 — Rui-Jie Zhu"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers56.txt")))
edits.append(("E14 count line",
    """THE COUNT: 281 named researchers and five companies — 242
across the 55 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 287 named researchers and five companies — 248
across the 56 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "63 checks stand run", "64 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054 and 055, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055 and 056, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection56.txt")))
a = body("edit_drawing55.txt", T55)
edits.append(("E18 drawing", a, body("edit_drawing56.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(746, 757))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch73_31.txt", T55)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch74_11.txt"), ("scroll", "ch74_12.txt"),
                 ("scroll", "ch74_13.txt"), ("scroll", "ch74_14.txt"),
                 ("scroll", "ch74_15.txt"), ("scroll", "ch74_16.txt"),
                 ("section", "ch74_21.txt"), ("scroll", "ch74_22.txt"),
                 ("section", "ch74_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 74 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
