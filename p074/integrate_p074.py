#!/usr/bin/env python3
"""Paper 074 integration: anchored edits + structural inserts.
Mirrors integrate_p073.py line for line. All five authors are
new to the book, so no returning-researcher drawing is needed;
the researchers entry is the fresh form at 1.5.6. The work is
Yonatan Bisk, Rowan Zellers, Ronan Le Bras, Jianfeng Gao &
Yejin Choi, 'PIQA: Reasoning about Physical Commonsense in
Natural Language' (arXiv:1911.11641v1, submitted 2019-11-26;
the record carries no later version -- v1 is the version of
record; AAAI 2020), queue rank 38, leg 35 of the network
walk -- a pre-processed pass: cluster AY extended (its tenth
paper; the examination country's smallest table, the pair
itself the unit of examination), the infrastructure founding
weighed under Chapter 84's restated condition and declined a
seventh time, cluster J weighed a twenty-first time and not
joined (the pair's scores the examined's own, spent at
grading; the filter's verdicts spent at construction, before
any judged computation exists; the human majority vote the
key itself), no foundation laid, no restructuring due (Pass
#41 set the next trigger at Paper 085 or 900 canonical
concepts). The registry-proof leg is the TLUF solver (Lean
exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p074/texts/"
T73 = "/home/hatch/workspace/thirst-quest/p073/texts/"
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
    "# World-model narrative — v87 (after Paper 073, 2026-11-25)",
    "# World-model narrative — v88 (after Paper 074, 2026-11-25)"))
a = body("edit_narrative73.txt", T73)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative74.txt")))
a = body("edit_srcindex73.txt", T73)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex74.txt")))
a = body("edit_ledger73.txt", T73)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger74.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (881 canonical concepts after Paper 073)",
    "CLUSTERS (888 canonical concepts after Paper 074)"))
a73 = body("edit_ay73.txt", T73)
tail_ay = a73[a73.index("Standoff map for the extension of\ncluster AY (1.2.875-1.2.881)"):]
assert tail_ay.startswith("Standoff map for the extension of"), repr(tail_ay[:60])
assert src.count(tail_ay) == 1, src.count(tail_ay)
edits.append(("E6 concept map AY extension", tail_ay, tail_ay + "\n\n" + body("edit_ay74.txt")))
a = body("edit_machines73.txt", T73)
assert a.startswith("Paper 073's machines (Chapter 91):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines74.txt")))
a = body("edit_tally73.txt", T73)
edits.append(("E9 tally", a, body("edit_tally74.txt")))
a = body("edit_ref73.txt", T73)
edits.append(("E10 reference append", a, a + " " + body("edit_ref74.txt")))
edits.append(("E11 standoff count",
    "and so on to 91.3.1 — 90 of them",
    "and so on to 92.3.1 — 91 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 085 or\n"
     "900 canonical concepts; questions\n"
     "stand open at Q330.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path74.txt")))
a = ("The author\n"
     "check (#81, 91.1.6) finds no\n"
     "evidence of use without naming\n"
     "for any of the seven.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers74.txt")))
edits.append(("E14 count line",
    """THE COUNT: 448 named researchers and six companies — 418
across the 73 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 453 named researchers and six companies — 423
across the 74 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "81 checks stand run", "82 checks stand run"))
edits.append(("E15b checks list",
    "067, 068, 069, 070, 071, 072 and 073, Studies",
    "067, 068, 069, 070, 071, 072, 073 and 074, Studies"))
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
     + body("edit_detection72.txt", T72) + "\n\n"
     + body("edit_detection73.txt", T73))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection74.txt")))
a = body("edit_drawing73.txt", T73)
edits.append(("E18 drawing", a, body("edit_drawing74.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(882, 889))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch91_31.txt", T73)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch92_11.txt"), ("scroll", "ch92_12.txt"),
                 ("scroll", "ch92_13.txt"), ("scroll", "ch92_14.txt"),
                 ("scroll", "ch92_15.txt"), ("scroll", "ch92_16.txt"),
                 ("section", "ch92_21.txt"), ("scroll", "ch92_22.txt"),
                 ("section", "ch92_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 92 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
