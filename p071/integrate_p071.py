#!/usr/bin/env python3
"""Paper 071 integration: anchored edits + structural inserts.
Mirrors integrate_p070.py line for line, minus the
restructuring-due record (none falls due) and plus the
returning-researcher handling for Charles Sutton, whose
novelty line is drawn inside this chapter's researchers
entry on Paper 069's precedent, adapted to a share held
collectively at Paper 017 (the E13 append carries it; no
separate E13b edit — the collective line stands untouched).
The work is Jacob Austin, Augustus Odena, Maxwell Nye,
Maarten Bosma, Henryk Michalewski, David Dohan, Ellen
Jiang, Carrie Cai, Michael Terry, Quoc Le & Charles
Sutton, 'Program Synthesis with Large Language Models'
(arXiv:2108.07732v1, submitted 2021-08-16; v1 the version
of record, the record showing no revision), queue rank
35, leg 32 of the network walk -- a pre-processed pass:
cluster AY extended (its seventh paper; the examination
country's second founding for code, filed one leg after
its sibling), the infrastructure founding weighed under
Chapter 84's restated condition and declined a fourth
time, cluster J weighed and not joined (verdicts spent at
an examination's construction or between runs, never
inside a judged computation), no foundation laid, no
restructuring due. The registry-proof leg is the TLUF
solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p071/texts/"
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
    "# World-model narrative — v84 (after Paper 070, 2026-11-25)",
    "# World-model narrative — v85 (after Paper 071, 2026-11-25)"))
a = body("edit_narrative70.txt", T70)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative71.txt")))
a = body("edit_srcindex70.txt", T70)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex71.txt")))
a = body("edit_ledger70.txt", T70)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger71.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (860 canonical concepts after Paper 070)",
    "CLUSTERS (867 canonical concepts after Paper 071)"))
a70 = body("edit_ay70.txt", T70)
tail_ay = a70[a70.index("stand on the exact-match verdict"):]
assert tail_ay.startswith("stand on the exact-match verdict"), repr(tail_ay[:60])
assert src.count(tail_ay) == 1, src.count(tail_ay)
edits.append(("E6 concept map AY extension", tail_ay, tail_ay + "\n\n" + body("edit_ay71.txt")))
a = body("edit_machines70.txt", T70)
assert a.startswith("Paper 070's machines (Chapter 88):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines71.txt")))
a = body("edit_tally70.txt", T70)
edits.append(("E9 tally", a, body("edit_tally71.txt")))
a = body("edit_ref70.txt", T70)
edits.append(("E10 reference append", a, a + " " + body("edit_ref71.txt")))
edits.append(("E11 standoff count",
    "and so on to 88.3.1 — 87 of them",
    "and so on to 89.3.1 — 88 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 080 or\n"
     "880 canonical concepts; questions\n"
     "stand open at Q318.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path71.txt")))
a = ("The author check (#78,\n"
     "88.1.6) finds no evidence of use\n"
     "without naming for any of the\n"
     "fifty-eight.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers71.txt")))
edits.append(("E14 count line",
    """THE COUNT: 427 named researchers and six companies — 388
across the 70 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 437 named researchers and six companies — 399
across the 71 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "78 checks stand run", "79 checks stand run"))
edits.append(("E15b checks list",
    "067, 068, 069 and 070, Studies",
    "067, 068, 069, 070 and 071, Studies"))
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
     + body("edit_detection70.txt", T70))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection71.txt")))
a = body("edit_drawing70.txt", T70)
edits.append(("E18 drawing", a, body("edit_drawing71.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(861, 868))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch88_31.txt", T70)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch89_11.txt"), ("scroll", "ch89_12.txt"),
                 ("scroll", "ch89_13.txt"), ("scroll", "ch89_14.txt"),
                 ("scroll", "ch89_15.txt"), ("scroll", "ch89_16.txt"),
                 ("section", "ch89_21.txt"), ("scroll", "ch89_22.txt"),
                 ("section", "ch89_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 89 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
