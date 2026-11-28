#!/usr/bin/env python3
"""Paper 061 integration: anchored edits + structural inserts.
Mirrors integrate_p060.py line for line, minus its E17
(Restructuring Pass log — none falls due this pass) and its
E19 (an in-place revision — none is made), and keeping its
foundation insert (of integrate_p040.py's shape). The work is
Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih, 'Trusting Your
Evidence: Hallucinate Less with Context-aware Decoding'
(arXiv:2305.14739v1), queue rank 25, leg 22 of the network
walk — the walk's ninth pre-processed pass: cluster AT
extended (its fifteenth paper; the contrast line named a
sub-country within it), cluster J weighed and not joined
(the contrast steers; it renders no verdict), one foundation
laid (1.3.377, pointwise mutual information), no held concept
revised. The registry-proof leg is the TLUF solver (Lean
exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p061/texts/"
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
    "# World-model narrative — v74 (after Paper 060, 2026-11-25)",
    "# World-model narrative — v75 (after Paper 061, 2026-11-25)"))
a = body("edit_narrative60.txt", T60)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative61.txt")))
a = body("edit_srcindex60.txt", T60)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex61.txt")))
a = body("edit_ledger60.txt", T60)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger61.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (790 canonical concepts after Paper 060)",
    "CLUSTERS (799 canonical concepts after Paper 061)"))
a = body("edit_at60.txt", T60)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at61.txt")))
a = body("edit_foundations60.txt", T60)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations61.txt")))
a60m = body("edit_machines60.txt", T60)
a = a60m[a60m.rfind("Home:"):]
assert a.startswith("Home: 78.1.2; concepts 1.2.680,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines61.txt")))
a = body("edit_tally60.txt", T60)
edits.append(("E9 tally", a, body("edit_tally61.txt")))
a = body("edit_ref60.txt", T60)
edits.append(("E10 reference append", a, a + " " + body("edit_ref61.txt")))
edits.append(("E11 standoff count",
    "and so on to 78.3.1 — 77 of them",
    "and so on to 79.3.1 — 78 of them"))
a60p = body("edit_path60.txt", T60)
a = a60p[a60p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q278."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path61.txt")))
a60r = body("edit_researchers60.txt", T60)
a = a60r[a60r.rfind("Dimitris Papailiopoulos stands at"):]
assert a.startswith("Dimitris Papailiopoulos stands at") and a.endswith("Chapter 56."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers61.txt")))
edits.append(("E14 count line",
    """THE COUNT: 310 named researchers and six companies — 271
across the 60 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 316 named researchers and six companies — 277
across the 61 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "68 checks stand run", "69 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059 and 060, Studies",
    "056, 057, 058, 059, 060 and 061, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57) + "\n\n"
     + body("edit_detection58.txt", T58) + "\n\n"
     + body("edit_detection59.txt", T59) + "\n\n"
     + body("edit_detection60.txt", T60))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection61.txt")))
a = body("edit_drawing60.txt", T60)
edits.append(("E18 drawing", a, body("edit_drawing61.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(791, 800))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f377.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch78_31.txt", T60)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch79_11.txt"), ("scroll", "ch79_12.txt"),
                 ("scroll", "ch79_13.txt"), ("scroll", "ch79_14.txt"),
                 ("scroll", "ch79_15.txt"), ("scroll", "ch79_16.txt"),
                 ("section", "ch79_21.txt"), ("scroll", "ch79_22.txt"),
                 ("section", "ch79_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 79 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
