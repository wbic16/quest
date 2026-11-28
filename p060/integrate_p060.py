#!/usr/bin/env python3
"""Paper 060 integration: anchored edits + structural inserts.
Mirrors integrate_p059.py line for line, plus the foundation
insert of integrate_p040.py and E19 (the in-place revision of
1.2.680, the held concept whose source paper this is). The work
is Yang, Lee, Nowak & Papailiopoulos, 'Looped Transformers are
Better at Learning Learning Algorithms' (arXiv:2311.12424v3),
queue rank 24, leg 21 of the network walk — the walk's eighth
pre-processed pass: cluster AT extended (its fourteenth paper,
and its ancestor), cluster J weighed and not joined (nothing in
the loop renders a verdict), Restructuring Pass #37 run in-pass
(Paper 060 was its own trigger), one foundation laid (1.3.376,
fixed-point iteration), one held concept revised (1.2.680). The
registry-proof leg is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p060/texts/"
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
    "# World-model narrative — v73 (after Paper 059, 2026-11-25)",
    "# World-model narrative — v74 (after Paper 060, 2026-11-25)"))
a = body("edit_narrative59.txt", T59)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative60.txt")))
a = body("edit_srcindex59.txt", T59)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex60.txt")))
a = body("edit_ledger59.txt", T59)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger60.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (783 canonical concepts after Paper 059)",
    "CLUSTERS (790 canonical concepts after Paper 060)"))
a = body("edit_at56.txt", T56)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at60.txt")))
a = body("edit_foundations59.txt", T59)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations60.txt")))
a59m = body("edit_machines59.txt", T59)
a = a59m[a59m.rfind("Home:"):]
assert a.startswith("Home: 77.1.2; concepts 1.2.615,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines60.txt")))
a = body("edit_tally59.txt", T59)
edits.append(("E9 tally", a, body("edit_tally60.txt")))
a = body("edit_ref59.txt", T59)
edits.append(("E10 reference append", a, a + " " + body("edit_ref60.txt")))
edits.append(("E11 standoff count",
    "and so on to 77.3.1 — 76 of them",
    "and so on to 78.3.1 — 77 of them"))
a59p = body("edit_path59.txt", T59)
a = a59p[a59p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q274."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path60.txt")))
a59r = body("edit_researchers59.txt", T59)
a = a59r[a59r.rfind("The author check\n(#67, 77.1.6) finds no"):]
assert a.startswith("The author check\n(#67, 77.1.6) finds no") and a.endswith("archive."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers60.txt")))
edits.append(("E14 count line",
    """THE COUNT: 307 named researchers and six companies — 268
across the 59 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 310 named researchers and six companies — 271
across the 60 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "67 checks stand run", "68 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058 and 059, Studies",
    "056, 057, 058, 059 and 060, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57) + "\n\n"
     + body("edit_detection58.txt", T58) + "\n\n"
     + body("edit_detection59.txt", T59))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection60.txt")))
p36 = body("edit_pass36.txt", T59)
anchor17 = p36[:60]
assert anchor17.startswith("- Pass #36 (2026-11-25; Paper 059"), repr(anchor17)
edits.append(("E17 pass 37 log", anchor17, body("edit_pass37.txt") + "\n" + anchor17))
a = body("edit_drawing59.txt", T59)
edits.append(("E18 drawing", a, body("edit_drawing60.txt") + "\n\n" + a))
edits.append(("E19 revision of 1.2.680",
    "and held apart at Restructuring Pass\n#31.",
    """and held apart at Restructuring Pass
#31.

Revision, 2026-11-25 (Paper 060): the
device's source paper is now filed
(Chapter 78) — Yang, Lee, Nowak &
Papailiopoulos, where the form is
Y(t+1) = M(Y(t) + P), spent by a
decoder trained from scratch, and the
ablation is the paper's Figure 3:
without the injection the loop
diverges past its trained horizon,
the input's influence fading with
every step. The device's ground now
stands in the book beside its uses."""))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(784, 791))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f376.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch77_31.txt", T59)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch78_11.txt"), ("scroll", "ch78_12.txt"),
                 ("scroll", "ch78_13.txt"), ("scroll", "ch78_14.txt"),
                 ("scroll", "ch78_15.txt"), ("scroll", "ch78_16.txt"),
                 ("section", "ch78_21.txt"), ("scroll", "ch78_22.txt"),
                 ("section", "ch78_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 78 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
