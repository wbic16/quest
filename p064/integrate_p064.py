#!/usr/bin/env python3
"""Paper 064 integration: anchored edits + structural inserts.
Mirrors integrate_p063.py line for line; no foundation insert
(no foundation is laid this pass) and no in-place revision of
a held concept. The work is Zhu, Zhang, Li, Shi, Duan, Wang,
Zhou, Banerjee & Qin, 'Beyond Parameters: Exploring Virtual
Logic Depth for Scaling Laws' (arXiv:2506.18233v3), queue
rank 28, leg 25 of the network walk -- a pre-processed pass:
cluster AT extended (its eighteenth paper; the founding
object measured as a scaling dimension, its yield split into
capacity and reasoning), cluster J weighed and not joined
(the work's verdicts are spent at grading, after computation
ends), no foundation laid. The registry-proof leg is the
TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p064/texts/"
T63 = "/home/hatch/workspace/thirst-quest/p063/texts/"
T62 = "/home/hatch/workspace/thirst-quest/p062/texts/"
T61 = "/home/hatch/workspace/thirst-quest/p061/texts/"
T60 = "/home/hatch/workspace/thirst-quest/p060/texts/"
T59 = "/home/hatch/workspace/thirst-quest/p059/texts/"
T58 = "/home/hatch/workspace/thirst-quest/p058/texts/"
T57 = "/home/hatch/workspace/thirst-quest/p057/texts/"
T56 = "/home/hatch/workspace/thirst-quest/p056/texts/"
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
    "# World-model narrative — v77 (after Paper 063, 2026-11-25)",
    "# World-model narrative — v78 (after Paper 064, 2026-11-25)"))
a = body("edit_narrative63.txt", T63)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative64.txt")))
a = body("edit_srcindex63.txt", T63)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex64.txt")))
a = body("edit_ledger63.txt", T63)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger64.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (816 canonical concepts after Paper 063)",
    "CLUSTERS (820 canonical concepts after Paper 064)"))
a = body("edit_at63.txt", T63)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at64.txt")))
a63m = body("edit_machines63.txt", T63)
a = a63m[a63m.rfind("Home:"):]
assert a.startswith("Home: 81.1.2; concepts 1.2.808,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines64.txt")))
a = body("edit_tally63.txt", T63)
edits.append(("E9 tally", a, body("edit_tally64.txt")))
a = body("edit_ref63.txt", T63)
edits.append(("E10 reference append", a, a + " " + body("edit_ref64.txt")))
edits.append(("E11 standoff count",
    "and so on to 81.3.1 — 80 of them",
    "and so on to 82.3.1 — 81 of them"))
a63p = body("edit_path63.txt", T63)
a = a63p[a63p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q290."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path64.txt")))
a63r = body("edit_researchers63.txt", T63)
a = a63r[a63r.rfind("The author check\n(#71, 81.1.6) finds no evidence of"):]
assert a.startswith("The author check") and a.endswith("the two."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers64.txt")))
edits.append(("E14 count line",
    """THE COUNT: 323 named researchers and six companies — 284
across the 63 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 332 named researchers and six companies — 293
across the 64 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "71 checks stand run", "72 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059, 060, 061, 062 and 063, Studies",
    "056, 057, 058, 059, 060, 061, 062, 063 and 064, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57) + "\n\n"
     + body("edit_detection58.txt", T58) + "\n\n"
     + body("edit_detection59.txt", T59) + "\n\n"
     + body("edit_detection60.txt", T60) + "\n\n"
     + body("edit_detection61.txt", T61) + "\n\n"
     + body("edit_detection62.txt", T62) + "\n\n"
     + body("edit_detection63.txt", T63))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection64.txt")))
a = body("edit_drawing63.txt", T63)
edits.append(("E18 drawing", a, body("edit_drawing64.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(817, 821))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch81_31.txt", T63)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch82_11.txt"), ("scroll", "ch82_12.txt"),
                 ("scroll", "ch82_13.txt"), ("scroll", "ch82_14.txt"),
                 ("scroll", "ch82_15.txt"), ("scroll", "ch82_16.txt"),
                 ("section", "ch82_21.txt"), ("scroll", "ch82_22.txt"),
                 ("section", "ch82_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 82 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
