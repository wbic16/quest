#!/usr/bin/env python3
"""Paper 077 integration: anchored edits + structural inserts.
Mirrors integrate_p076.py line for line. Four authors return
from earlier papers (Zellers and Bisk from Paper 074, their
vectors drawn in this chapter's researchers entry on Paper
072's precedent; Holtzman from Paper 067, drawn likewise;
Choi from Papers 074 and 075, her drawn vector updated);
one is new (Farhadi). The work is Rowan Zellers, Ari
Holtzman, Yonatan Bisk, Ali Farhadi & Yejin Choi,
'HellaSwag: Can a Machine Really Finish Your Sentence?'
(arXiv:1905.07830v1, the only version, submitted
2019-05-19; ACL 2019), queue rank 41, leg 38 of the
network walk -- a pre-processed pass: cluster AY extended
(its twelfth paper; the examination rebuilt against its
solver), one held concept revised in place (1.2.884, the
adversarial filter -- its parent algorithm's founding form
entered from this work's appendices), the infrastructure
founding weighed under Chapter 84's restated condition and
declined a ninth time, cluster J weighed a twenty-fourth
time and not joined (the filter's verdicts spent at
construction, before any judged computation exists; the
validation verdicts likewise; the human majority vote the
key itself; the four-way scorer consulting no reference),
no foundation laid, no restructuring due (Pass #42 set
the next trigger at Paper 090 or 920 canonical concepts).
The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24). Single-writer discipline: the builder's
sha256 is asserted at the head, before any edit."""
import hashlib, sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
EXPECTED_BUILDER_SHA = "31a5669652a09d1ed5007184a05ed0db20274d1959389676807c3206164c80ea"
actual = hashlib.sha256(open(BUILDER, "rb").read()).hexdigest()
if actual != EXPECTED_BUILDER_SHA:
    print(f"STOP: builder sha256 {actual} != integrated state {EXPECTED_BUILDER_SHA}")
    sys.exit(1)
print("builder sha256 verified:", actual)
T = "/home/hatch/workspace/thirst-quest/p077/texts/"
T76 = "/home/hatch/workspace/thirst-quest/p076/texts/"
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
    "# World-model narrative — v90 (after Paper 076, 2026-11-25)",
    "# World-model narrative — v91 (after Paper 077, 2026-11-25)"))
a = body("edit_narrative76.txt", T76)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative77.txt")))
a = body("edit_srcindex76.txt", T76)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex77.txt")))
a = body("edit_ledger76.txt", T76)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger77.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (901 canonical concepts after Paper 076)",
    "CLUSTERS (907 canonical concepts after Paper 077)"))
a75 = body("edit_ay75.txt", T75)
tail_ay = a75[a75.index("Standoff map for the extension of\ncluster AY (1.2.889-1.2.895)"):]
assert tail_ay.startswith("Standoff map for the extension of"), repr(tail_ay[:60])
assert src.count(tail_ay) == 1, src.count(tail_ay)
edits.append(("E6 concept map AY extension", tail_ay, tail_ay + "\n\n" + body("edit_ay77.txt")))
a = body("edit_machines76.txt", T76)
assert a.startswith("Paper 076's machines (Chapter 94):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines77.txt")))
a = body("edit_tally76.txt", T76)
edits.append(("E9 tally", a, body("edit_tally77.txt")))
a = body("edit_ref76.txt", T76)
edits.append(("E10 reference append", a, a + " " + body("edit_ref77.txt")))
edits.append(("E11 standoff count",
    "and so on to 94.3.1 — 93 of them",
    "and so on to 95.3.1 — 94 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 090 or\n"
     "920 canonical concepts; questions\n"
     "stand open at Q343.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path77.txt")))
a = ("author check (#84, 94.1.6) finds\n"
     "no evidence of use without\n"
     "naming for any of the five.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers77.txt")))
edits.append(("E14 count line",
    """THE COUNT: 459 named researchers and six companies — 429
across the 76 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 460 named researchers and six companies — 430
across the 77 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "84 checks stand run", "85 checks stand run"))
edits.append(("E15b checks list",
    "073, 074, 075 and 076, Studies",
    "073, 074, 075, 076 and 077, Studies"))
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
     + body("edit_detection75.txt", T75) + "\n\n"
     + body("edit_detection76.txt", T76))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection77.txt")))
a = body("edit_drawing76.txt", T76)
edits.append(("E18 drawing", a, body("edit_drawing77.txt") + "\n\n" + a))
tail884 = ("The gap named below stands, and\n"
           "gains its founding form: the bias\n"
           "removed is one model's portrait,\n"
           "here RoBERTa's.")
assert src.count(tail884) == 1, src.count(tail884)
edits.append(("E19 revision 1.2.884", tail884, tail884 + "\n\n" + body("rev884b.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(902, 908))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch94_31.txt", T76)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch95_11.txt"), ("scroll", "ch95_12.txt"),
                 ("scroll", "ch95_13.txt"), ("scroll", "ch95_14.txt"),
                 ("scroll", "ch95_15.txt"), ("scroll", "ch95_16.txt"),
                 ("section", "ch95_21.txt"), ("scroll", "ch95_22.txt"),
                 ("section", "ch95_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 95 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
