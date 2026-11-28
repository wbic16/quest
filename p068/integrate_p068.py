#!/usr/bin/env python3
"""Paper 068 integration: anchored edits + structural inserts.
Mirrors integrate_p067.py line for line, with the foundation
machinery of integrate_p066.py (this paper lays 1.3.380, the
score), and two anchored in-place revisions of held concepts
(1.2.800 and 1.2.801, whose old bodies are extracted from the
builder by header rather than hand-copied). The work is
Jonathan Ho & Tim Salimans, 'Classifier-Free Diffusion
Guidance' (arXiv:2207.12598v1, submitted 2022-07-26; v1 the
only version), queue rank 32, leg 29 of the network walk --
a pre-processed pass: cluster AV extended (its third paper;
the founding text of the device its second resident spends),
AT kinship recorded as the mirror of Chapter 80's filing,
cluster J weighed and not joined (the combination steers the
trajectory; the founding paper itself denies it renders any
classifier's verdict; the weighing testifies on Q288 as
narrowed at Chapters 84 and 85), one foundation laid, two
held concepts revised in place. No restructuring falls due
(Pass #39 set the next trigger at Paper 075 or 860 canonical
concepts; this filing leaves 848). The registry-proof leg is
the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p068/texts/"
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
    "# World-model narrative — v81 (after Paper 067, 2026-11-25)",
    "# World-model narrative — v82 (after Paper 068, 2026-11-25)"))
a = body("edit_narrative67.txt", T67)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative68.txt")))
a = body("edit_srcindex67.txt", T67)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex68.txt")))
a = body("edit_ledger67.txt", T67)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger68.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (843 canonical concepts after Paper 067)",
    "CLUSTERS (848 canonical concepts after Paper 068)"))
a = body("edit_av59.txt", T59)
tail_av = a[a.rfind("Standoff\nmap for the extension of cluster AV\n(1.2.776-1.2.783):"):]
assert tail_av.startswith("Standoff\nmap for the extension of cluster AV\n(1.2.776-1.2.783):"), repr(tail_av[:60])
assert src.count(tail_av) == 1, src.count(tail_av)
edits.append(("E6 concept map AV extension", tail_av, tail_av + "\n\n" + body("edit_av68.txt")))
a = body("edit_foundations66.txt", T66)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations68.txt")))
a67m = body("edit_machines67.txt", T67)
a = a67m[a67m.rfind("Home:"):]
assert a.startswith("Home: 85.1.2; concepts 1.2.836,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines68.txt")))
a = body("edit_tally67.txt", T67)
edits.append(("E9 tally", a, body("edit_tally68.txt")))
a = body("edit_ref67.txt", T67)
edits.append(("E10 reference append", a, a + " " + body("edit_ref68.txt")))
edits.append(("E11 standoff count",
    "and so on to 85.3.1 — 84 of them",
    "and so on to 86.3.1 — 85 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 075 or\n"
     "860 canonical concepts; questions\n"
     "stand open at Q306.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path68.txt")))
a = ("The author check (#75,\n"
     "85.1.6) finds no evidence of use\n"
     "without naming for any of the\n"
     "eight.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers68.txt")))
edits.append(("E14 count line",
    """THE COUNT: 365 named researchers and six companies — 326
across the 67 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 367 named researchers and six companies — 328
across the 68 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "75 checks stand run", "76 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059, 060, 061, 062, 063, 064, 065, 066 and 067, Studies",
    "056, 057, 058, 059, 060, 061, 062, 063, 064, 065, 066, 067 and 068, Studies"))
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
     + body("edit_detection67.txt", T67))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection68.txt")))
a = body("edit_drawing67.txt", T67)
edits.append(("E18 drawing", a, body("edit_drawing68.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
# Revisions of held concepts 1.2.800 / 1.2.801: bodies located
# by their headers in the builder source, never hand-copied.
for head, fn in [("# 1.2.800 — classifier-free guidance", "edit_800.txt"),
                 ("# 1.2.801 — the implicit classifier", "edit_801.txt")]:
    marker = '"""' + head
    assert src.count(marker) == 1, (head, src.count(marker))
    i = src.index(marker) + 3
    j = src.index('"""', i)
    old_body = src[i:j].strip("\n").strip()
    assert old_body.startswith(head), old_body[:60]
    src = src[:i] + body(fn) + "\n" + src[j:]
    print(f"ok revision {head}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(844, 849))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f380.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch85_31.txt", T67)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch86_11.txt"), ("scroll", "ch86_12.txt"),
                 ("scroll", "ch86_13.txt"), ("scroll", "ch86_14.txt"),
                 ("scroll", "ch86_15.txt"), ("scroll", "ch86_16.txt"),
                 ("section", "ch86_21.txt"), ("scroll", "ch86_22.txt"),
                 ("section", "ch86_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 86 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
