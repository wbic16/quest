#!/usr/bin/env python3
"""Paper 062 integration: anchored edits + structural inserts.
Mirrors integrate_p061.py line for line, keeping its foundation
insert (of integrate_p040.py's shape); no in-place revision of
a held concept is made this pass. The work is Sanchez, Fan,
Spangher, Levi, Ammanamanchi & Biderman, 'Stay on Topic with
Classifier-Free Guidance' (arXiv:2306.17806v1), queue rank 26,
leg 23 of the network walk — the walk's tenth pre-processed
pass: cluster AT extended through the contrast line (its
sixteenth paper; the line's seventh shape of reference and
its ancestor-device), AV kinship recorded at 80.2.2, cluster
J weighed and not joined (the combination steers; it renders
no verdict), one foundation laid (1.3.378, Bayes' rule), no
held concept revised. The registry-proof leg is the TLUF
solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p062/texts/"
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
    "# World-model narrative — v75 (after Paper 061, 2026-11-25)",
    "# World-model narrative — v76 (after Paper 062, 2026-11-25)"))
a = body("edit_narrative61.txt", T61)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative62.txt")))
a = body("edit_srcindex61.txt", T61)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex62.txt")))
a = body("edit_ledger61.txt", T61)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger62.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (799 canonical concepts after Paper 061)",
    "CLUSTERS (807 canonical concepts after Paper 062)"))
a = body("edit_at61.txt", T61)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at62.txt")))
a = body("edit_foundations61.txt", T61)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations62.txt")))
a61m = body("edit_machines61.txt", T61)
a = a61m[a61m.rfind("Home:"):]
assert a.startswith("Home: 79.1.2; concepts 1.2.791,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines62.txt")))
a = body("edit_tally61.txt", T61)
edits.append(("E9 tally", a, body("edit_tally62.txt")))
a = body("edit_ref61.txt", T61)
edits.append(("E10 reference append", a, a + " " + body("edit_ref62.txt")))
edits.append(("E11 standoff count",
    "and so on to 79.3.1 — 78 of them",
    "and so on to 80.3.1 — 79 of them"))
a61p = body("edit_path61.txt", T61)
a = a61p[a61p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q282."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path62.txt")))
a61r = body("edit_researchers61.txt", T61)
a = a61r[a61r.rfind("Scott Wen-tau Yih stands at"):]
assert a.startswith("Scott Wen-tau Yih stands at") and a.endswith("for any of the six."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers62.txt")))
edits.append(("E14 count line",
    """THE COUNT: 316 named researchers and six companies — 277
across the 61 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 322 named researchers and six companies — 283
across the 62 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "69 checks stand run", "70 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059, 060 and 061, Studies",
    "056, 057, 058, 059, 060, 061 and 062, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57) + "\n\n"
     + body("edit_detection58.txt", T58) + "\n\n"
     + body("edit_detection59.txt", T59) + "\n\n"
     + body("edit_detection60.txt", T60) + "\n\n"
     + body("edit_detection61.txt", T61))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection62.txt")))
a = body("edit_drawing61.txt", T61)
edits.append(("E18 drawing", a, body("edit_drawing62.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(800, 808))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f378.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch79_31.txt", T61)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch80_11.txt"), ("scroll", "ch80_12.txt"),
                 ("scroll", "ch80_13.txt"), ("scroll", "ch80_14.txt"),
                 ("scroll", "ch80_15.txt"), ("scroll", "ch80_16.txt"),
                 ("section", "ch80_21.txt"), ("scroll", "ch80_22.txt"),
                 ("section", "ch80_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 80 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
