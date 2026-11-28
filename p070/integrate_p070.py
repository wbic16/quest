#!/usr/bin/env python3
"""Paper 070 integration: anchored edits + structural inserts.
Mirrors integrate_p069.py line for line, minus the foundations
insert and the returning-researcher novelty update (this paper
lays no foundation and all fifty-eight authors are new), and
plus the AY cluster-map extension anchored on the tail of
Paper 066's AY extension. The work is Mark Chen, Jerry Tworek,
Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto,
Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph,
Greg Brockman, Alex Ray, Raul Puri, Gretchen Krueger, Michael
Petrov, Heidy Khlaaf, Girish Sastry, Pamela Mishkin, Brooke
Chan, Scott Gray, Nick Ryder, Mikhail Pavlov, Alethea Power,
Lukasz Kaiser, Mohammad Bavarian, Clemens Winter, Philippe
Tillet, Felipe Petroski Such, Dave Cummings, Matthias
Plappert, Fotios Chantzis, Elizabeth Barnes, Ariel
Herbert-Voss, William Hebgen Guss, Alex Nichol, Alex Paino,
Nikolas Tezak, Jie Tang, Igor Babuschkin, Suchir Balaji,
Shantanu Jain, William Saunders, Christopher Hesse, Andrew
N. Carr, Jan Leike, Josh Achiam, Vedant Misra, Evan
Morikawa, Alec Radford, Matthew Knight, Miles Brundage, Mira
Murati, Katie Mayer, Peter Welinder, Bob McGrew, Dario
Amodei, Sam McCandlish, Ilya Sutskever & Wojciech Zaremba,
'Evaluating Large Language Models Trained on Code'
(arXiv:2107.03374v2, submitted 2021-07-07, revised
2021-07-14; v2 the version of record), queue rank 34, leg 31
of the network walk -- a pre-processed pass: cluster AY
extended (its sixth paper; the examination country's
founding table for code, filed after its audit), the
infrastructure founding weighed under Chapter 84's restated
condition and declined a third time, cluster J weighed and
not joined (every verdict spent after the judged computation
or one stage above it, at the curriculum's gate), no
foundation laid. A restructuring falls due with this filing
(860 canonical concepts reach the line Pass #39 set); the
restructure stands for its own pass. The registry-proof leg
is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p070/texts/"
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
    "# World-model narrative — v83 (after Paper 069, 2026-11-25)",
    "# World-model narrative — v84 (after Paper 070, 2026-11-25)"))
a = body("edit_narrative69.txt", T69)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative70.txt")))
a = body("edit_srcindex69.txt", T69)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex70.txt")))
a = body("edit_ledger69.txt", T69)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger70.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (853 canonical concepts after Paper 069)",
    "CLUSTERS (860 canonical concepts after Paper 070)"))
a66 = body("edit_ay66.txt", T66)
tail_ay = a66[a66.index("work's substance. AV:"):]
assert tail_ay.startswith("work's substance. AV:"), repr(tail_ay[:60])
assert src.count(tail_ay) == 1, src.count(tail_ay)
edits.append(("E6 concept map AY extension", tail_ay, tail_ay + "\n\n" + body("edit_ay70.txt")))
a69m = body("edit_machines69.txt", T69)
a = a69m
assert a.startswith("Paper 069's machines (Chapter 87):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines70.txt")))
a = body("edit_tally69.txt", T69)
edits.append(("E9 tally", a, body("edit_tally70.txt")))
a = body("edit_ref69.txt", T69)
edits.append(("E10 reference append", a, a + " " + body("edit_ref70.txt")))
edits.append(("E11 standoff count",
    "and so on to 87.3.1 — 86 of them",
    "and so on to 88.3.1 — 87 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 075 or\n"
     "860 canonical concepts; questions\n"
     "stand open at Q314.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path70.txt")))
a = ("The author check (#77,\n"
     "87.1.6) finds no evidence of use\n"
     "without naming for any of the\n"
     "three.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers70.txt")))
edits.append(("E14 count line",
    """THE COUNT: 369 named researchers and six companies — 330
across the 69 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 427 named researchers and six companies — 388
across the 70 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "77 checks stand run", "78 checks stand run"))
edits.append(("E15b checks list",
    "067, 068 and 069, Studies",
    "067, 068, 069 and 070, Studies"))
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
     + body("edit_detection69.txt", T69))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection70.txt")))
a = body("edit_drawing69.txt", T69)
edits.append(("E18 drawing", a, body("edit_drawing70.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(854, 861))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch87_31.txt", T69)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch88_11.txt"), ("scroll", "ch88_12.txt"),
                 ("scroll", "ch88_13.txt"), ("scroll", "ch88_14.txt"),
                 ("scroll", "ch88_15.txt"), ("scroll", "ch88_16.txt"),
                 ("section", "ch88_21.txt"), ("scroll", "ch88_22.txt"),
                 ("section", "ch88_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 88 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
