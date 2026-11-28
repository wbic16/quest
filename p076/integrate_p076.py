#!/usr/bin/env python3
"""Paper 076 integration: anchored edits + structural inserts.
Mirrors integrate_p075.py line for line. Four authors are new
(Dehghani, Gouws, Vinyals, Uszkoreit); one returns (Kaiser,
from Papers 070 and 072 — his vector drawn at Paper 072's
filing, carried forward in this chapter's researchers entry).
The work is Mostafa Dehghani, Stephan Gouws, Oriol Vinyals,
Jakob Uszkoreit & Lukasz Kaiser, 'Universal Transformers'
(arXiv:1807.03819v3, submitted 2018-07-10 as v1, v2 of
2019-02-23, v3 of 2019-03-05; ICLR 2019), queue rank 40, leg
37 of the network walk -- a pre-processed pass: cluster AT
extended (its twentieth paper; the cluster's founding
ancestor, filed in its own right at last), one held concept
revised in place (1.2.523, the looped Transformer — standing
on its source), cluster J weighed a twenty-third time and
not joined (the halting decision read off the run's own
state and spent on the run's length; no reference distinct
from the judged object consulted for any verdict), no
foundation laid, and a restructuring due (901 canonical
concepts cross the 900 line Pass #41 set; the restructure
runs as its own pass). The registry-proof leg is the TLUF
solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p076/texts/"
T75 = "/home/hatch/workspace/thirst-quest/p075/texts/"
T74 = "/home/hatch/workspace/thirst-quest/p074/texts/"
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
    "# World-model narrative — v89 (after Paper 075, 2026-11-25)",
    "# World-model narrative — v90 (after Paper 076, 2026-11-25)"))
a = body("edit_narrative75.txt", T75)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative76.txt")))
a = body("edit_srcindex75.txt", T75)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex76.txt")))
a = body("edit_ledger75.txt", T75)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger76.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (895 canonical concepts after Paper 075)",
    "CLUSTERS (901 canonical concepts after Paper 076)"))
a67 = body("edit_at67.txt", T67)
tail_at = a67[a67.index("Standoff\nmap for the extension\n(1.2.836-1.2.843)"):]
assert tail_at.startswith("Standoff\nmap for the extension"), repr(tail_at[:60])
assert src.count(tail_at) == 1, src.count(tail_at)
edits.append(("E6 concept map AT extension", tail_at, tail_at + "\n\n" + body("edit_at76.txt")))
a = body("edit_machines75.txt", T75)
assert a.startswith("Paper 075's machines (Chapter 93):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines76.txt")))
a = body("edit_tally75.txt", T75)
edits.append(("E9 tally", a, body("edit_tally76.txt")))
a = body("edit_ref75.txt", T75)
edits.append(("E10 reference append", a, a + " " + body("edit_ref76.txt")))
edits.append(("E11 standoff count",
    "and so on to 93.3.1 — 92 of them",
    "and so on to 94.3.1 — 93 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 085 or\n"
     "900 canonical concepts; questions\n"
     "stand open at Q339.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path76.txt")))
a = ("The author\n"
     "check (#83, 93.1.6) finds no\n"
     "evidence of use without naming\n"
     "for any of the four.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers76.txt")))
edits.append(("E14 count line",
    """THE COUNT: 455 named researchers and six companies — 425
across the 75 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 459 named researchers and six companies — 429
across the 76 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "83 checks stand run", "84 checks stand run"))
edits.append(("E15b checks list",
    "067, 068, 069, 070, 071, 072, 073, 074 and 075, Studies",
    "067, 068, 069, 070, 071, 072, 073, 074, 075 and 076, Studies"))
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
     + body("edit_detection73.txt", T73) + "\n\n"
     + body("edit_detection74.txt", T74) + "\n\n"
     + body("edit_detection75.txt", T75))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection76.txt")))
a = body("edit_drawing75.txt", T75)
edits.append(("E18 drawing", a, body("edit_drawing76.txt") + "\n\n" + a))
tail523 = ("Prairie et al.; Chen et al.). Source:\n"
           "Paper 038.")
assert src.count(tail523) == 1, src.count(tail523)
edits.append(("E19 revision 1.2.523", tail523, tail523 + "\n\n" + body("rev523.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(896, 902))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch93_31.txt", T75)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch94_11.txt"), ("scroll", "ch94_12.txt"),
                 ("scroll", "ch94_13.txt"), ("scroll", "ch94_14.txt"),
                 ("scroll", "ch94_15.txt"), ("scroll", "ch94_16.txt"),
                 ("section", "ch94_21.txt"), ("scroll", "ch94_22.txt"),
                 ("section", "ch94_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 94 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
