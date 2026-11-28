#!/usr/bin/env python3
"""Paper 063 integration: anchored edits + structural inserts.
Mirrors integrate_p062.py line for line, minus its foundation
insert (no foundation is laid this pass); no in-place revision
of a held concept is made this pass. The work is O'Brien &
Lewis, 'Contrastive Decoding Improves Reasoning in Large
Language Models' (arXiv:2309.09117v2), queue rank 27, leg 24
of the network walk — a pre-processed pass: cluster AT
extended through the contrast line (its seventeenth paper;
the founding shape, two models, in its second filing, spent
on reasoning), cluster J weighed and not joined (generation
steers; the ranking mode's evidence never leaves the pair),
no foundation laid. The registry-proof leg is the TLUF
solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p063/texts/"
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
    "# World-model narrative — v76 (after Paper 062, 2026-11-25)",
    "# World-model narrative — v77 (after Paper 063, 2026-11-25)"))
a = body("edit_narrative62.txt", T62)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative63.txt")))
a = body("edit_srcindex62.txt", T62)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex63.txt")))
a = body("edit_ledger62.txt", T62)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger63.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (807 canonical concepts after Paper 062)",
    "CLUSTERS (816 canonical concepts after Paper 063)"))
a = body("edit_at62.txt", T62)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at63.txt")))
a62m = body("edit_machines62.txt", T62)
a = a62m[a62m.rfind("Home:"):]
assert a.startswith("Home: 80.1.2; concepts 1.2.800,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines63.txt")))
a = body("edit_tally62.txt", T62)
edits.append(("E9 tally", a, body("edit_tally63.txt")))
a = body("edit_ref62.txt", T62)
edits.append(("E10 reference append", a, a + " " + body("edit_ref63.txt")))
edits.append(("E11 standoff count",
    "and so on to 80.3.1 — 79 of them",
    "and so on to 81.3.1 — 80 of them"))
a62p = body("edit_path62.txt", T62)
a = a62p[a62p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q286."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path63.txt")))
a62r = body("edit_researchers62.txt", T62)
a = a62r[a62r.rfind("Stella Biderman\nstands at"):]
assert a.startswith("Stella Biderman\nstands at") and a.endswith("of the\nsix."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers63.txt")))
edits.append(("E14 count line",
    """THE COUNT: 322 named researchers and six companies — 283
across the 62 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 323 named researchers and six companies — 284
across the 63 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "70 checks stand run", "71 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059, 060, 061 and 062, Studies",
    "056, 057, 058, 059, 060, 061, 062 and 063, Studies"))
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
     + body("edit_detection62.txt", T62))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection63.txt")))
a = body("edit_drawing62.txt", T62)
edits.append(("E18 drawing", a, body("edit_drawing63.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(808, 817))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch80_31.txt", T62)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch81_11.txt"), ("scroll", "ch81_12.txt"),
                 ("scroll", "ch81_13.txt"), ("scroll", "ch81_14.txt"),
                 ("scroll", "ch81_15.txt"), ("scroll", "ch81_16.txt"),
                 ("section", "ch81_21.txt"), ("scroll", "ch81_22.txt"),
                 ("section", "ch81_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 81 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
