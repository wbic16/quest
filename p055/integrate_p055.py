#!/usr/bin/env python3
"""Paper 055 integration: anchored edits + structural inserts.
Mirrors integrate_p054.py. The work is Ouro (Zhu et al.,
'Scaling Latent Reasoning via Looped Language Models',
arXiv:2510.25741v1), queue rank 19, leg 16 of the network
walk — the walk's second pre-processed pass: cluster AT
extended (its twelfth paper, its second to pretrain the
trajectory at scale), cluster J weighed and not joined, no
foundation laid, no word coined. One addition beyond the
mirror: the concept count crosses the 740 line set at Pass
#33, so Restructuring Pass #34 falls due in-pass and is
logged (E17, on integrate_p053.py's pattern). The registry-
proof leg is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p055/texts/"
T54 = "/home/hatch/workspace/thirst-quest/p054/texts/"
T53 = "/home/hatch/workspace/thirst-quest/p053/texts/"
T52 = "/home/hatch/workspace/thirst-quest/p052/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v68 (after Paper 054, 2026-11-24)",
    "# World-model narrative — v69 (after Paper 055, 2026-11-24)"))
a = body("edit_narrative54.txt", T54)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative55.txt")))
a = body("edit_srcindex54.txt", T54)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex55.txt")))
a = body("edit_ledger54.txt", T54)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger55.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (732 canonical concepts after Paper 054)",
    "CLUSTERS (745 canonical concepts after Paper 055)"))
a54at = body("edit_at54.txt", T54)
a = a54at[a54at.find("Standoff map for the extension"):]
assert a.startswith("Standoff map for the extension\n(1.2.722-1.2.732)"), repr(a[:60])
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at55.txt")))
a = body("edit_foundations54.txt", T54)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations55.txt")))
a54m = body("edit_machines54.txt", T54)
a = a54m[a54m.rfind("Home:"):]
assert a.startswith("Home: 72.1.2; concepts 1.2.722,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines55.txt")))
a = body("edit_tally54.txt", T54)
edits.append(("E9 tally", a, body("edit_tally55.txt")))
a = body("edit_ref54.txt", T54)
edits.append(("E10 reference append", a, a + " " + body("edit_ref55.txt")))
edits.append(("E11 standoff count",
    "and so on to 72.3.1 — 71 of them",
    "and so on to 73.3.1 — 72 of them"))
a54p = body("edit_path54.txt", T54)
a = a54p[a54p.find("NEXT:"):]
assert a.startswith("NEXT: the next\nrestructuring pass falls due") and a.endswith("Q253."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path55.txt")))
a = body("edit_researchers54.txt", T54).split("\n\n")[-1]
assert a.startswith("PAPER 054 — Yuechi Zhou"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers55.txt")))
edits.append(("E14 count line",
    """THE COUNT: 248 named researchers and five companies — 209
across the 54 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 281 named researchers and five companies — 242
across the 55 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "62 checks stand run", "63 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053 and 054, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054 and 055, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection55.txt")))
p33 = body("edit_pass33.txt", T53)
anchor17 = p33[:60]
assert anchor17.startswith("- Pass #33 (2026-11-24; Paper 053"), repr(anchor17)
edits.append(("E17 pass 34 log", anchor17, body("edit_pass34.txt") + "\n" + anchor17))
a = body("edit_drawing54.txt", T54)
edits.append(("E18 drawing", a, body("edit_drawing55.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(733, 746))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch72_31.txt", T54)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch73_11.txt"), ("scroll", "ch73_12.txt"),
                 ("scroll", "ch73_13.txt"), ("scroll", "ch73_14.txt"),
                 ("scroll", "ch73_15.txt"), ("scroll", "ch73_16.txt"),
                 ("section", "ch73_21.txt"), ("scroll", "ch73_22.txt"),
                 ("section", "ch73_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 73 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
