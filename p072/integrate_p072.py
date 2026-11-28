#!/usr/bin/env python3
"""Paper 072 integration: anchored edits + structural inserts.
Mirrors integrate_p071.py line for line, plus the
returning-researcher handling for the seven authors
returning from Paper 070, whose novelty vectors are drawn
inside this chapter's researchers entry (their Paper 070
balances drawn first on the standing basis, this filing's
increments carried whole — Paper 071's precedent, where
the share was held collectively; here the deltas stand
per-author at 88.1.5). The work is Karl Cobbe, Vineet
Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun,
Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob
Hilton, Reiichiro Nakano, Christopher Hesse & John
Schulman, 'Training Verifiers to Solve Math Word
Problems' (arXiv:2110.14168v2, submitted 2021-10-27; v2
revised 2021-11-18, the version of record), queue rank
36, leg 33 of the network walk -- a pre-processed pass:
cluster AY extended (its eighth paper; the examination
country's founding for mathematics, and its first trained
judge), the infrastructure founding weighed under Chapter
84's restated condition and declined a fifth time,
cluster J weighed a nineteenth time and not joined (the
labels train the judge before any judged run; the
selection spends verdicts on finished candidates after
each run; the token-level verdict that runs along the
judged object's length is never spent), no foundation
laid, no restructuring due. The registry-proof leg is
the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p072/texts/"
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
    "# World-model narrative — v85 (after Paper 071, 2026-11-25)",
    "# World-model narrative — v86 (after Paper 072, 2026-11-25)"))
a = body("edit_narrative71.txt", T71)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative72.txt")))
a = body("edit_srcindex71.txt", T71)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex72.txt")))
a = body("edit_ledger71.txt", T71)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger72.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (867 canonical concepts after Paper 071)",
    "CLUSTERS (874 canonical concepts after Paper 072)"))
a71 = body("edit_ay71.txt", T71)
tail_ay = a71[a71.index("stand on the executed verdict they"):]
assert tail_ay.startswith("stand on the executed verdict they"), repr(tail_ay[:60])
assert src.count(tail_ay) == 1, src.count(tail_ay)
edits.append(("E6 concept map AY extension", tail_ay, tail_ay + "\n\n" + body("edit_ay72.txt")))
a = body("edit_machines71.txt", T71)
assert a.startswith("Paper 071's machines (Chapter 89):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines72.txt")))
a = body("edit_tally71.txt", T71)
edits.append(("E9 tally", a, body("edit_tally72.txt")))
a = body("edit_ref71.txt", T71)
edits.append(("E10 reference append", a, a + " " + body("edit_ref72.txt")))
edits.append(("E11 standoff count",
    "and so on to 89.3.1 — 88 of them",
    "and so on to 90.3.1 — 89 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 080 or\n"
     "880 canonical concepts; questions\n"
     "stand open at Q322.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path72.txt")))
a = ("The author\n"
     "check (#79, 89.1.6) finds no\n"
     "evidence of use without naming for\n"
     "any of the eleven.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers72.txt")))
edits.append(("E14 count line",
    """THE COUNT: 437 named researchers and six companies — 399
across the 71 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 442 named researchers and six companies — 411
across the 72 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "79 checks stand run", "80 checks stand run"))
edits.append(("E15b checks list",
    "067, 068, 069, 070 and 071, Studies",
    "067, 068, 069, 070, 071 and 072, Studies"))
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
     + body("edit_detection71.txt", T71))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection72.txt")))
a = body("edit_drawing71.txt", T71)
edits.append(("E18 drawing", a, body("edit_drawing72.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(868, 875))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch89_31.txt", T71)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch90_11.txt"), ("scroll", "ch90_12.txt"),
                 ("scroll", "ch90_13.txt"), ("scroll", "ch90_14.txt"),
                 ("scroll", "ch90_15.txt"), ("scroll", "ch90_16.txt"),
                 ("section", "ch90_21.txt"), ("scroll", "ch90_22.txt"),
                 ("section", "ch90_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 90 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
