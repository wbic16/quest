#!/usr/bin/env python3
"""Paper 073 integration: anchored edits + structural inserts.
Mirrors integrate_p072.py line for line, plus the
returning-researcher handling for the one author returning
from Paper 065, whose novelty vector is drawn inside this
chapter's researchers entry (his Paper 065 balance drawn
first on the standing basis, this filing's increments
carried whole -- Paper 072's precedent, where seven
returners were drawn the same way; Paper 065's twenty-three
new authors received no score lines at 1.5.6, so the
drawing happens here). The work is Dan Hendrycks, Collin
Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song
& Jacob Steinhardt, 'Measuring Massive Multitask Language
Understanding' (arXiv:2009.03300v3, v1 submitted
2020-09-07; v2 2020-09-21; v3 revised 2021-01-12, the
version of record; ICLR 2021), queue rank 37, leg 34 of
the network walk -- a pre-processed pass: cluster AY
extended (its ninth paper; the examination country's
broadest table, the union of its single-domain residents'
domains), the infrastructure founding weighed under
Chapter 84's restated condition and declined a sixth
time, cluster J weighed a twentieth time and not joined
(the key consulted at grading after the run; the worked
examples spent as steering before it; the calibration
reading spent in no computation; the audit's verdict
spent on the table's own standing), no foundation laid,
a restructuring falling due (881 canonical concepts,
across the 880 line Pass #40 set) and standing for its
own pass. The registry-proof leg is the TLUF solver
(Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p073/texts/"
T72 = "/home/hatch/workspace/thirst-quest/p072/texts/"
T71 = "/home/hatch/workspace/thirst-quest/p071/texts/"
T70 = "/home/hatch/workspace/thirst-quest/p070/texts/"
T69 = "/home/hatch/workspace/thirst-quest/p069/texts/"
T68 = "/home/hatch/workspace/thirst-quest/p068/texts/"
T67 = "/home/hatch/workspace/thirst-quest/p067/texts/"
T66 = "/home/hatch/workspace/thirst-quest/p066/texts/"
T65 = "/home/hatch/workspace/thirst-quest/p065/texts/"
T64 = "/home/hatch/workspace/thirst-quest/p064/texts/"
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
    "# World-model narrative — v86 (after Paper 072, 2026-11-25)",
    "# World-model narrative — v87 (after Paper 073, 2026-11-25)"))
a = body("edit_narrative72.txt", T72)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative73.txt")))
a = body("edit_srcindex72.txt", T72)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex73.txt")))
a = body("edit_ledger72.txt", T72)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger73.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (874 canonical concepts after Paper 072)",
    "CLUSTERS (881 canonical concepts after Paper 073)"))
a72 = body("edit_ay72.txt", T72)
tail_ay = a72[a72.index("Standoff map for the extension of\ncluster AY (1.2.868-1.2.874)"):]
assert tail_ay.startswith("Standoff map for the extension of"), repr(tail_ay[:60])
assert src.count(tail_ay) == 1, src.count(tail_ay)
edits.append(("E6 concept map AY extension", tail_ay, tail_ay + "\n\n" + body("edit_ay73.txt")))
a = body("edit_machines72.txt", T72)
assert a.startswith("Paper 072's machines (Chapter 90):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines73.txt")))
a = body("edit_tally72.txt", T72)
edits.append(("E9 tally", a, body("edit_tally73.txt")))
a = body("edit_ref72.txt", T72)
edits.append(("E10 reference append", a, a + " " + body("edit_ref73.txt")))
edits.append(("E11 standoff count",
    "and so on to 90.3.1 — 89 of them",
    "and so on to 91.3.1 — 90 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 080 or\n"
     "880 canonical concepts; questions\n"
     "stand open at Q326.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path73.txt")))
a = ("The author\n"
     "check (#80, 90.1.6) finds no\n"
     "evidence of use without naming\n"
     "for any of the twelve.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers73.txt")))
edits.append(("E14 count line",
    """THE COUNT: 442 named researchers and six companies — 411
across the 72 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 448 named researchers and six companies — 418
across the 73 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "80 checks stand run", "81 checks stand run"))
edits.append(("E15b checks list",
    "067, 068, 069, 070, 071 and 072, Studies",
    "067, 068, 069, 070, 071, 072 and 073, Studies"))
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
     + body("edit_detection63.txt", T63) + "\n\n"
     + body("edit_detection64.txt", T64) + "\n\n"
     + body("edit_detection65.txt", T65) + "\n\n"
     + body("edit_detection66.txt", T66) + "\n\n"
     + body("edit_detection67.txt", T67) + "\n\n"
     + body("edit_detection68.txt", T68) + "\n\n"
     + body("edit_detection69.txt", T69) + "\n\n"
     + body("edit_detection70.txt", T70) + "\n\n"
     + body("edit_detection71.txt", T71) + "\n\n"
     + body("edit_detection72.txt", T72))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection73.txt")))
a = body("edit_drawing72.txt", T72)
edits.append(("E18 drawing", a, body("edit_drawing73.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(875, 882))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch90_31.txt", T72)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch91_11.txt"), ("scroll", "ch91_12.txt"),
                 ("scroll", "ch91_13.txt"), ("scroll", "ch91_14.txt"),
                 ("scroll", "ch91_15.txt"), ("scroll", "ch91_16.txt"),
                 ("section", "ch91_21.txt"), ("scroll", "ch91_22.txt"),
                 ("section", "ch91_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 91 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
