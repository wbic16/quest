#!/usr/bin/env python3
"""Paper 065 integration: anchored edits + structural inserts.
Mirrors integrate_p064.py line for line; no foundation insert
(no foundation is laid this pass) and no in-place revision of
a held concept. The work is Gao, Tow, Abbasi, Biderman,
Black, DiPofi, Foster, Golding, Hsu, Le Noac'h, Li, McDonell,
Muennighoff, Ociepa, Phang, Reynolds, Schoelkopf, Skowron,
Sutawika, Tang, Thite, Wang, Wang & Zou, 'A framework for
few-shot language model evaluation' (the LM Evaluation
Harness, Zenodo deposit v0.4.0, DOI
10.5281/zenodo.10256836), queue rank 29, leg 26 of the
network walk -- a pre-processed pass: cluster AY extended
(its fourth paper; the examination's apparatus filed in
itself), cluster J weighed and not joined (the harness
consults the key at grading, after the judged computation
ends), no foundation laid. Restructuring Pass #38 falls due
at this taking-in and is integrated in a second step
(integrate_restructure_p065.py), so the TLUF preserve leg
can run across the filing and across the restructure
separately. The registry-proof leg is the TLUF solver (Lean
exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p065/texts/"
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
    "# World-model narrative — v78 (after Paper 064, 2026-11-25)",
    "# World-model narrative — v79 (after Paper 065, 2026-11-25)"))
a = body("edit_narrative64.txt", T64)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative65.txt")))
a = body("edit_srcindex64.txt", T64)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex65.txt")))
a = body("edit_ledger64.txt", T64)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger65.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (820 canonical concepts after Paper 064)",
    "CLUSTERS (827 canonical concepts after Paper 065)"))
a = "the table's strings are compared and\nread, not run."
assert src.count(a) == 1, src.count(a)
edits.append(("E6 concept map AY extension", a, a + "\n\n" + body("edit_ay65.txt")))
a64m = body("edit_machines64.txt", T64)
a = a64m[a64m.rfind("Home:"):]
assert a.startswith("Home: 82.1.2; concepts 1.2.817,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines65.txt")))
a = body("edit_tally64.txt", T64)
edits.append(("E9 tally", a, body("edit_tally65.txt")))
a = body("edit_ref64.txt", T64)
edits.append(("E10 reference append", a, a + " " + body("edit_ref65.txt")))
edits.append(("E11 standoff count",
    "and so on to 82.3.1 — 81 of them",
    "and so on to 83.3.1 — 82 of them"))
a64p = body("edit_path64.txt", T64)
a = a64p[a64p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q294."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path65.txt")))
a = ("The author\ncheck (#72, 82.1.6) finds no\n"
     "evidence of use without naming for\nany of the nine.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers65.txt")))
edits.append(("E14 count line",
    """THE COUNT: 332 named researchers and six companies — 293
across the 64 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 355 named researchers and six companies — 316
across the 65 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "72 checks stand run", "73 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059, 060, 061, 062, 063 and 064, Studies",
    "056, 057, 058, 059, 060, 061, 062, 063, 064 and 065, Studies"))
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
     + body("edit_detection64.txt", T64))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection65.txt")))
a = body("edit_drawing64.txt", T64)
edits.append(("E18 drawing", a, body("edit_drawing65.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(821, 828))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch82_31.txt", T64)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch83_11.txt"), ("scroll", "ch83_12.txt"),
                 ("scroll", "ch83_13.txt"), ("scroll", "ch83_14.txt"),
                 ("scroll", "ch83_15.txt"), ("scroll", "ch83_16.txt"),
                 ("section", "ch83_21.txt"), ("scroll", "ch83_22.txt"),
                 ("section", "ch83_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 83 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
